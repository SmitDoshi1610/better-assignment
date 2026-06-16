from dataclasses import dataclass, asdict


@dataclass
class Alarm:
    id: int
    time: str
    label: str
    enabled: bool = True
    recurring: bool = False

    def to_dict(self):
        return asdict(self)