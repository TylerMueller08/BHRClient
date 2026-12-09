from dataclasses import dataclass

@dataclass(frozen=True)
class Step:
    name: str
    command: str
    expect: tuple
    button: str = ""
    delay: float = 0.0
    color: str = "#888888"
    skip_when: tuple = ()
    resync: bool = True
    locked: bool = False