import re
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from datetime import date
from typing import Any


@dataclass(frozen=True)
class LocataireDTO:
    nom: str
    prenom: str
    sexe: str
    telephone: str
    email: str
    dateNaissance: str | None = None
    id: int | None = None

    def __post_init__(self) -> None:
        if self.id is not None and (
            isinstance(self.id, bool) or not isinstance(self.id, int) or self.id <= 0
        ):
            raise ValueError("id doit être un entier strictement positif.")
        object.__setattr__(self, "nom", self._required_string(self.nom, "nom"))
        object.__setattr__(self, "prenom", self._required_string(self.prenom, "prenom"))
        object.__setattr__(self, "sexe", self._required_string(self.sexe, "sexe"))
        object.__setattr__(
            self, "telephone", self._required_string(self.telephone, "telephone")
        )
        object.__setattr__(self, "email", self._required_string(self.email, "email"))
        if self.dateNaissance is not None:
            object.__setattr__(
                self,
                "dateNaissance",
                self._required_string(self.dateNaissance, "dateNaissance"),
            )
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", self.dateNaissance) is None:
                raise ValueError(
                    "dateNaissance doit être une date valide au format AAAA-MM-JJ."
                )
            try:
                date.fromisoformat(self.dateNaissance)
            except ValueError as error:
                raise ValueError(
                    "dateNaissance doit être une date valide au format AAAA-MM-JJ."
                ) from error

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "LocataireDTO":
        if not isinstance(data, Mapping):
            raise ValueError("Le corps de la requête doit être un objet JSON.")

        try:
            return cls(
                id=data.get("id"),
                nom=data["nom"],
                prenom=data["prenom"],
                sexe=data["sexe"],
                telephone=data["telephone"],
                email=data["email"],
                dateNaissance=data.get("dateNaissance"),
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
