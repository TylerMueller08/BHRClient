from backend.channel import Output
from backend.channel_groups import BY_KEY

def _need(condition, message):
    if not condition:
        raise ValueError(message)

def check(main, abort):
    for step in main + abort:
        _need(isinstance(BY_KEY.get(step.command), Output), f"{step.name}: '{step.command}' is not an Output channel")
        _need(len(step.expect) > 0, f"{step.name}: needs at least one expected rocket state")
    _need(main[0].button != "", "the first main step must be a button press")
    _need(all(step.button == "" for step in abort), "abort steps must run by themselves")