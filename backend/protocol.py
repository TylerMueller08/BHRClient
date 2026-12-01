#
#   Dashboard -> Rocket     CMD,<code>,<id>
#   Rocket -> Dashboard     ACK,<id>
#
#   Display anything else in plain text.
#

import math
from backend.channel_groups import INPUTS

def encode_command(code, msg_id):
    return f"CMD,{code},{msg_id}\n".encode("ascii")

def parse_line(line):
    """Returns ("telemetry", {key: value}), ("ack", id), "text", line), or (None, None) for a blank line."""

    line = line.strip()
    if not line:
        return None, None

    parts = [part.strip() for part in line.split(",")]

    if len(parts) == 2 and parts[0] == "ACK" and parts[1].isdigit():
        return "ack", int(parts[1])

    count = len(INPUTS)
    if len(parts) in (count, count + 1):
        try:
            numbers = [float(part) for part in parts[:count]]
        except ValueError:
            return "text", line
        if all(math.isfinite(number) for number in numbers):
            return "telemetry", {channel.key: numbers[channel.column] for channel in INPUTS}

    return "text", line