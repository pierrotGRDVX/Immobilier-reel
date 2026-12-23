from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class AdresseFormateeDTO:
    id: int
    libelle: str

    def __post_init__(self) -> None:
        if isinstance(self.id, bool) or not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("id doit être un entier strictement positif.")
        if not isinstance(self.libelle, str) or not self.libelle.strip():
            raise ValueError("libelle doit être une chaîne non vide.")
        object.__setattr__(self, "libelle", self.libelle.strip())

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
