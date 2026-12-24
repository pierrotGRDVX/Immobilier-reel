from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class AdresseDTO:
    villeId: int
    nomRue: str
    numeroRue: str
    complement: str = ""
    id: int | None = None

    def __post_init__(self) -> None:
        if self.id is not None and (
            isinstance(self.id, bool) or not isinstance(self.id, int) or self.id <= 0
        ):
            raise ValueError("id doit être un entier strictement positif.")
        if (
            isinstance(self.villeId, bool)
            or not isinstance(self.villeId, int)
            or self.villeId <= 0
        ):
            raise ValueError("villeId doit être un entier strictement positif.")
        object.__setattr__(self, "nomRue", self._required_string(self.nomRue, "nomRue"))
        object.__setattr__(self, "numeroRue", self._optional_string(self.numeroRue, "numeroRue"))
        object.__setattr__(self, "complement", self._optional_string(self.complement, "complement"))

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "AdresseDTO":
        if not isinstance(data, Mapping):
            raise ValueError("Le corps de la requête doit être un objet JSON.")

        try:
            return cls(
                id=data.get("id"),
                villeId=data["villeId"],
                nomRue=data["nomRue"],
                numeroRue=data.get("numeroRue", ""),
                complement=data.get("complement", ""),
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

    @staticmethod
    def _optional_string(value: Any, fieldName: str) -> str:
        if not isinstance(value, str):
            raise ValueError(f"{fieldName} doit être une chaîne.")
        return value.strip()
