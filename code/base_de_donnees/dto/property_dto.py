from collections.abc import Mapping
from dataclasses import asdict, dataclass
from math import isfinite
from typing import Any


@dataclass(frozen=True)
class PropertyDTO:
    name: str
    address: str
    priceEur: float
    surfaceM2: float
    description: str = ""
    etatBienId: int | None = None
    locataireId: int | None = None
    id: str | None = None

    def __post_init__(self) -> None:
        if self.id is not None:
            object.__setattr__(self, "id", self._required_string(self.id, "id"))
        if self.etatBienId is not None and (
            isinstance(self.etatBienId, bool)
            or not isinstance(self.etatBienId, int)
            or self.etatBienId <= 0
        ):
            raise ValueError("etatBienId doit être un entier strictement positif.")
        if self.locataireId is not None and (
            isinstance(self.locataireId, bool)
            or not isinstance(self.locataireId, int)
            or self.locataireId <= 0
        ):
            raise ValueError("locataireId doit être un entier strictement positif.")
        object.__setattr__(self, "name", self._required_string(self.name, "name"))
        object.__setattr__(self, "address", self._required_string(self.address, "address"))
        object.__setattr__(self, "description", self._optional_string(self.description, "description"))

        priceEur = self._number(self.priceEur, "priceEur")
        if priceEur < 0:
            raise ValueError("priceEur doit être positif ou nul.")
        object.__setattr__(self, "priceEur", priceEur)

        surfaceM2 = self._number(self.surfaceM2, "surfaceM2")
        if surfaceM2 <= 0:
            raise ValueError("surfaceM2 doit être strictement positif.")
        object.__setattr__(self, "surfaceM2", surfaceM2)

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "PropertyDTO":
        if not isinstance(data, Mapping):
            raise ValueError("Le corps de la requête doit être un objet JSON.")

        try:
            return cls(
                id=data.get("id"),
                name=data["name"],
                address=data["address"],
                priceEur=data["priceEur"],
                surfaceM2=data["surfaceM2"],
                description=data.get("description", ""),
                etatBienId=data.get("etatBienId"),
                locataireId=data.get("locataireId"),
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

    @staticmethod
    def _number(value: Any, fieldName: str) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{fieldName} doit être un nombre.")
        numberValue = float(value)
        if not isfinite(numberValue):
            raise ValueError(f"{fieldName} doit être un nombre fini.")
        return numberValue
