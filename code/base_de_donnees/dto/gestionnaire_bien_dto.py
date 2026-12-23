from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class GestionnaireBienDTO:
    nom: str
    adresse: str
    id: int | None = None

    def __post_init__(self) -> None:
        if self.id is not None and (
            isinstance(self.id, bool) or not isinstance(self.id, int) or self.id <= 0
        ):
            raise ValueError("id doit être un entier strictement positif.")
        object.__setattr__(self, "nom", self._required_string(self.nom, "nom"))
        object.__setattr__(
            self, "adresse", self._required_string(self.adresse, "adresse")
        )

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "GestionnaireBienDTO":
        if not isinstance(data, Mapping):
            raise ValueError("Le corps de la requête doit être un objet JSON.")

        try:
            return cls(
                id=data.get("id"),
                nom=data["nom"],
                adresse=data["adresse"],
            )
        except KeyError as error:
            raise ValueError(f"Champ obligatoire manquant : {error.args[0]}.") from error

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @staticmethod
    def _required_string(value: Any, fieldName: str) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{fieldName} doit être une chaîne non vide.")
        return value.strip()
