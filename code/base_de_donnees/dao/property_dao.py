import json
import re
from dataclasses import replace
from pathlib import Path
from uuid import uuid4

from base_de_donnees.dto.property_dto import PropertyDTO

PROPERTY_FILE_NAME = "property.json"
PROPERTY_ID_PATTERN = re.compile(r"^[0-9a-f]{32}$")


class PropertyDAO:
    def __init__(self, storageDir: str | Path) -> None:
        self.storageDir = Path(storageDir)
        self.storageDir.mkdir(parents=True, exist_ok=True)

    def get_all(self) -> list[PropertyDTO]:
        properties = [
            self._read(propertyFile)
            for propertyFile in sorted(self.storageDir.glob(f"*/{PROPERTY_FILE_NAME}"))
        ]
        return sorted(properties, key=lambda propertyDTO: propertyDTO.name.casefold())

    def get_by_id(self, propertyId: str) -> PropertyDTO:
        propertyFile = self._property_file(propertyId)
        if not propertyFile.is_file():
            raise KeyError(propertyId)
        return self._read(propertyFile)

    def create(self, propertyDTO: PropertyDTO) -> PropertyDTO:
        propertyId = uuid4().hex
        createdProperty = replace(propertyDTO, id=propertyId)
        propertyDir = self.storageDir / propertyId
        propertyDir.mkdir()
        self._write(createdProperty)
        return createdProperty

    def update(self, propertyId: str, propertyDTO: PropertyDTO) -> PropertyDTO:
        self.get_by_id(propertyId)
        updatedProperty = replace(propertyDTO, id=propertyId)
        self._write(updatedProperty)
        return updatedProperty

    def delete(self, propertyId: str) -> None:
        propertyFile = self._property_file(propertyId)
        if not propertyFile.is_file():
            raise KeyError(propertyId)
        propertyFile.unlink()
        try:
            propertyFile.parent.rmdir()
        except OSError:
            pass

    def _property_file(self, propertyId: str) -> Path:
        if not isinstance(propertyId, str) or PROPERTY_ID_PATTERN.fullmatch(propertyId) is None:
            raise ValueError("Identifiant de bien invalide.")
        return self.storageDir / propertyId / PROPERTY_FILE_NAME

    def _read(self, propertyFile: Path) -> PropertyDTO:
        data = json.loads(propertyFile.read_text(encoding="utf-8"))
        propertyDTO = PropertyDTO.from_dict(data)
        if propertyDTO.id != propertyFile.parent.name:
            raise ValueError("L’identifiant du bien ne correspond pas à son dossier.")
        return propertyDTO

    def _write(self, propertyDTO: PropertyDTO) -> None:
        if propertyDTO.id is None:
            raise ValueError("L’identifiant du bien est obligatoire pour l’écriture.")
        propertyFile = self._property_file(propertyDTO.id)
        propertyFile.parent.mkdir(parents=True, exist_ok=True)
        serializedProperty = json.dumps(propertyDTO.to_dict(), ensure_ascii=False, indent=2) + "\n"
        propertyFile.write_text(serializedProperty, encoding="utf-8")
