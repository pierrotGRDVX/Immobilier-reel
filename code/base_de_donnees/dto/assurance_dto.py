from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class AssuranceDTO:
    numeroAssure: str
    numeroContrat: str
    nomAgence: str
    adresseAgence: str
    personneId: int
    id: int | None = None

    def __post_init__(self) -> None:
        if self.id is not None and (
            isinstance(self.id, bool) or not isinstance(self.id, int) or self.id <= 0
        ):
            raise ValueError("id doit être un entier strictement positif.")
        if (
            isinstance(self.personneId, bool)
            or not isinstance(self.personneId, int)
            or self.personneId <= 0
        ):
            raise ValueError("personneId doit être un entier strictement positif.")
        object.__setattr__(
            self,
            "numeroAssure",
            self._required_string(self.numeroAssure, "numeroAssure"),
        )
        object.__setattr__(
            self,
            "numeroContrat",
            self._required_string(self.numeroContrat, "numeroContrat"),
        )
        object.__setattr__(self, "nomAgence", self._required_string(self.nomAgence, "nomAgence"))
        object.__setattr__(
            self,
            "adresseAgence",
            self._required_string(self.adresseAgence, "adresseAgence"),
        )

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "AssuranceDTO":
        if not isinstance(data, Mapping):
            raise ValueError("Le corps de la requête doit être un objet JSON.")

        try:
            return cls(
                id=data.get("id"),
                numeroAssure=data["numeroAssure"],
                numeroContrat=data["numeroContrat"],
                nomAgence=data["nomAgence"],
                adresseAgence=data["adresseAgence"],
                personneId=data["personneId"],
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
