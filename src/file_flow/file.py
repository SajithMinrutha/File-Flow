from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class File:
    file_name: str
    size: int
    lines: int
    words: int
    SHA256: int

    def to_dict(self):
        return asdict(self)
