import math, time

from backend.sequence_check import check
from backend.sequence_steps import ABORT, ABORTING, MAIN, START

CONFIRM_TIMEOUT = 5.0
MAX_ATTEMPTS = 3
RETRY_DELAY = 1.0

READY = "ready"
WAITING = "waiting"
COUNTDOWN = "countdown"
DONE = "done"
FAILED = "failed"

class Sequence:
    def __init__(self, send, clock=time.monotonic):
        check(MAIN, ABORT)
        self._send = send
        self._clock = clock
        self._rocket_state = None
        self.reset()

    def reset(self):
        self._steps = MAIN
        self._i = 0
        self._phase = READY
        self._attempts = 0
        self._deadline = 0.0
        self.aborted = False
        self.name, self.color = START
        self.note = ""

    def forget_rocket(self):
        self._rocket_state = None

    @property
    def _step(self):
        return self._steps[self._i]

    @property
    def button(self):
        if self._phase in (DONE, FAILED):
            return "RESET"
        if self._phase == READY:
            return self._step.button
        return self._step.button + "..." if self._step.button else "AUTOMATIC"

    @property
    def button_enabled(self):
        if self._phase in (DONE, FAILED):
            return True
        return self._phase == READY and bool(self._step.button) and not self._step.locked

    @property
    def button_hold(self):
        return self._phase == READY

    @property
    def button_color(self):
        return self._step.color if self._phase == READY else "#4A4F57"

    @property
    def can_abort(self):
        if self._phase == DONE:
            return False
        return not self.aborted or self._phase == FAILED

    def press(self):
        if self._phase == READY:
            self._attempts = 0
            self._run()
        elif self._phase in (DONE, FAILED):
            self.reset()

    def abort(self):
        if not self.can_abort:
            return
        self.aborted = True
        self.name, self.color = ABORTING
        self._steps = ABORT
        self._i = 0
        self._enter()

    def on_telemetry(self, state):
        self._rocket_state = state
        if self._phase == WAITING and state in self._step.expect:
            self._confirm()
        elif self._phase == READY and not self.aborted:
            self._resync(state)

    def _resync(self, state):
        for j in range(len(self._steps) - 1, self._i - 1, -1):
            step = self._steps[j]
            if step.button and step.resync and state in step.expect:
                self._i = j
                self._confirm()
                return

    def tick(self):
        now = self._clock()
        if self._phase == COUNTDOWN:
            remaining = self._deadline - now
            if remaining <= 0:
                self._run()
            else:
                self.note = f"{self._step.command.upper()} in {math.ceil(remaining)} s"
        elif self._phase == WAITING and now >= self._deadline:
            self._unconfirmed("no reply")

    def _enter(self, skipped=False):
        if self._i >= len(self._steps):
            self._phase = DONE
            self.note = ""
            return
        step = self._step
        self._attempts = 0
        if self._rocket_state in step.skip_when:
            self._i += 1
            self._enter(skipped=True)
        elif step.button:
            self._phase = READY
            self.note = ""
        else:
            self._phase = COUNTDOWN
            self._deadline = self._clock() + (0 if skipped else step.delay)
            if self._deadline <= self._clock():
                self._run()

    def _run(self):
        step = self._step
        if self._send(step.command):
            self._phase = WAITING
            self._deadline = self._clock() + CONFIRM_TIMEOUT
            self.note = f"Sent {step.command.upper()}, waiting for the rocket to respond."
        else:
            self._unconfirmed("send failed")\

    def _confirm(self):
        step = self._step
        self.name, self.color = step.name, step.color
        self._i += 1
        self._enter()

    def _unconfirmed(self, reason):
        step = self._step
        if step.button:
            self._phase = READY
            self.note = f"{step.command.upper()} not confirmed ({reason}), try again"
        elif self._attempts < MAX_ATTEMPTS:
            self._attempts += 1
            self._phase = COUNTDOWN
            self._deadline = self._clock() + RETRY_DELAY
        else:
            self._phase = FAILED
            self.note = f"{step.command.upper()} not confirmed ({reason}), check the rocket"