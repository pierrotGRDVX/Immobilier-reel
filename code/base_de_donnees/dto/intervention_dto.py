from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any

from base_de_donnees.dto.validation import (
    iso_date,
    optional_positive_int,
    optional_positive_number,
    optional_string,
    required_string,
)


@dataclass(frozen=True)
class InterventionDTO:
    typeIntervention: str
    dateIntervention: str
    description: str = ""
    cout: float | None = None
    statut: str = "prévue"
    prestataire: str = ""
    bienId: str | None = None
    id: int | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "typeIntervention",
            required_string(self.typeIntervention, "typeIntervention"),
        )
        object.__setattr__(
            self,
            "dateIntervention",
            iso_date(self.dateIntervention, "dateIntervention"),
        )
        object.__setattr__(
            self,
            "description",
            optional_string(self.description, "description"),
        )
        object.__setattr__(self, "cout", optional_positive_number(self.cout, "cout"))
        object.__setattr__(self, "statut", required_string(self.statut, "statut"))
        object.__setattr__(
            self,
            "prestataire",
            optional_string(self.prestataire, "prestataire"),
        )
        if self.bienId is not None:
            object.__setattr__(self, "bienId", required_string(self.bienId, "bienId"))
        object.__setattr__(self, "id", optional_positive_int(self.id, "id"))

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "InterventionDTO":
        if not isinstance(data, Mapping):
            raise ValueError("Le corps de la requête doit être un objet JSON.")
        try:
            return cls(
                typeIntervention=data["typeIntervention"],
                dateIntervention=data["dateIntervention"],
                description=data.get("description", ""),
                cout=data.get("cout"),
                statut=data.get("statut", "prévue"),
                prestataire=data.get("prestataire", ""),
                bienId=data.get("bienId"),
                id=data.get("id"),
            )
        except KeyError as error:
            raise ValueError(f"Champ obligatoire manquant : {error.args[0]}.") from error

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
