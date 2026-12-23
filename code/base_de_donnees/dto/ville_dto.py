from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class VilleDTO:
    id: int
    nom: str
    codePostal: str

    def __post_init__(self) -> None:
        if isinstance(self.id, bool) or not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("id doit être un entier strictement positif.")
        object.__setattr__(self, "nom", self._required_string(self.nom, "nom"))
        object.__setattr__(self, "codePostal", self._required_string(self.codePostal, "codePostal"))

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @staticmethod
    def _required_string(value: Any, fieldName: str) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{fieldName} doit être une chaîne non vide.")
        return value.strip()
