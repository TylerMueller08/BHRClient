"""
A channel is a singular named quantity sent across the link:

    INPUT    rocket -> dashboard    a measurement (pressure, temperature, state, etc.)
    OUTPUT   dashboard -> rocket    a command (arm, load, fire, etc.)
"""

from dataclasses import dataclass, field

@dataclass(frozen=True)
class Input:
    key: str
    label: str
    quantity: str
    unit: str = ""
    column: int = 0
    min: float = 0
    max: float = 100
    decimals: int = 1
    color: str = "#CCCCCC"
    states: dict = field(default_factory=dict)
    gauge: bool = True

    @property
    def is_gauge(self):
        return self.gauge and not self.states

    @property
    def is_status(self):
        return bool(self.states)

    def to_qml(self):
        return {
            "key": self.key, "label": self.label, "quantity": self.quantity, "unit": self.unit,
            "min": self.min, "max": self.max, "decimals": self.decimals, "color": self.color,
            "states": {str(v): {"text": text, "color": color} for v, (text, color) in self.states.items()},
        }

@dataclass(frozen=True)
class Output:
    key: str
    label: str
    code: int # Sent as CMD,<code>,<id>.