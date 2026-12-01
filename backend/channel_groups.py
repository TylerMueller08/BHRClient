from backend.channel import Input, Output
from backend.channel_check import check
from backend.channels import CHANNELS

check(CHANNELS)

INPUTS = sorted((channel for channel in CHANNELS if isinstance(channel, Input)), key=lambda channel: channel.column)
OUTPUTS = [channel for channel in CHANNELS if isinstance(channel, Output)]
GAUGES = [channel for channel in INPUTS if channel.is_gauge]
STATUSES = [channel for channel in INPUTS if not channel.is_gauge]
BY_KEY = {channel.key: channel for channel in CHANNELS}