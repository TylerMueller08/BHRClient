import time
from backend.protocol import encode_command

ACK_TIMEOUT = 0.3   # Seconds to wait for an ACK before retrying.
MAX_RETRIES = 10    # 10 x 0.3 s is about 3 seconds, then the command is labeled as failed.

class CommandQueue:
    def __init__(self, write, log, set_status, clock=time.monotonic):
        self._write = write
        self._log = log
        self._set_status = set_status
        self._clock = clock
        self._next_id = 0
        self._output = None
        self._id = 0
        self._retries = 0
        self._sent_at = 0.0

    def _packet(self):
        return f"CMD,{self._output.code},{self._id}"

    def send(self, output):
        self._output = output
        self._id = self._next_id
        self._next_id = (self._next_id + 1) % 256
        self._retries = 0
        self._set_status(f"Sent {self._packet()}, waiting for ACK...")
        self._transmit()

    def _transmit(self):
        packet = self._packet()
        self._sent_at = self._clock()
        self._log("SENT", packet if self._retries == 0 else f"retry {self._retries}/{MAX_RETRIES}: {packet}")
        if not self._write(encode_command(self._output.code, self._id)):
            self._output = None
            self._log("ERROR", f"Could not send {packet}")
            self._set_status(f"FAILED: {packet}")

    def handle_ack(self, msg_id):
        if self._output is None or msg_id != self._id:
            return
        packet = self._packet()
        self._output = None
        self._log("SYSTEM", f"ACK received: {packet}")
        self._set_status(f"SUCCESS: {packet}")

    def tick(self):
        if self._output is None or self._clock() - self._sent_at < ACK_TIMEOUT:
            return
        if self._retries >= MAX_RETRIES:
            packet = self._packet()
            self._output = None
            self._log("ERROR", f"No ACK, giving up: {packet}")
            self._set_status(f"FAILED (no response): {packet}")
        else:
            self._retries += 1
            self._set_status(f"Retry {self._retries}: {self._packet()}")
            self._transmit()

    def cancel(self):
        if self._output is not None:
            packet = self._packet()
            self._output = None
            self._log("SYSTEM", f"{packet} cancelled, disconnected")
            self._set_status("Disconnected")