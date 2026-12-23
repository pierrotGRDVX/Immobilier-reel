from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any

from base_de_donnees.dto.validation import (
    iso_date,
    optional_iso_date,
    optional_positive_int,
    optional_string,
    positive_int,
    required_string,
)


@dataclass(frozen=True)
class AffectationGestionnaireDTO:
    gestionnaireId: int
    dateDebut: str
    numeroContrat: str = ""
    dateFin: str | None = None
    bienId: str | None = None
    id: int | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "gestionnaireId",
            positive_int(self.gestionnaireId, "gestionnaireId"),
        )
        object.__setattr__(self, "dateDebut", iso_date(self.dateDebut, "dateDebut"))
        object.__setattr__(
            self,
            "numeroContrat",
            optional_string(self.numeroContrat, "numeroContrat"),
        )
        object.__setattr__(self, "dateFin", optional_iso_date(self.dateFin, "dateFin"))
        if self.dateFin is not None and self.dateFin <= self.dateDebut:
            raise ValueError("dateFin doit être postérieure à dateDebut.")
        if self.bienId is not None:
            object.__setattr__(self, "bienId", required_string(self.bienId, "bienId"))
        object.__setattr__(self, "id", optional_positive_int(self.id, "id"))

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "AffectationGestionnaireDTO":
        if not isinstance(data, Mapping):
            raise ValueError("Le corps de la requête doit être un objet JSON.")
        try:
            return cls(
                gestionnaireId=data["gestionnaireId"],
                dateDebut=data["dateDebut"],
                numeroContrat=data.get("numeroContrat", ""),
                dateFin=data.get("dateFin"),
                bienId=data.get("bienId"),
                id=data.get("id"),
            )
        except KeyError as error:
            raise ValueError(f"Champ obligatoire manquant : {error.args[0]}.") from error

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
