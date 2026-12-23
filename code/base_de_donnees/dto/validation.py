from datetime import date
from math import isfinite
from typing import Any


def required_string(value: Any, fieldName: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{fieldName} doit être une chaîne non vide.")
    return value.strip()


def optional_string(value: Any, fieldName: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{fieldName} doit être une chaîne.")
    return value.strip()


def positive_int(value: Any, fieldName: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{fieldName} doit être un entier strictement positif.")
    return value


def optional_positive_int(value: Any, fieldName: str) -> int | None:
    if value is None:
        return None
    return positive_int(value, fieldName)


def iso_date(value: Any, fieldName: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{fieldName} doit être une date ISO YYYY-MM-DD.")
    try:
        parsedDate = date.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f"{fieldName} doit être une date ISO YYYY-MM-DD.") from error
    if parsedDate.isoformat() != value:
        raise ValueError(f"{fieldName} doit être une date ISO YYYY-MM-DD.")
    return value


def optional_iso_date(value: Any, fieldName: str) -> str | None:
    if value is None:
        return None
    return iso_date(value, fieldName)


def optional_positive_number(value: Any, fieldName: str) -> float | None:
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{fieldName} doit être un nombre.")
    numberValue = float(value)
    if not isfinite(numberValue) or numberValue < 0:
        raise ValueError(f"{fieldName} doit être un nombre fini positif ou nul.")
    return numberValue
