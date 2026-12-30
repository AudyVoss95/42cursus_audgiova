from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Any


class SpaceStation(BaseModel):

    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def show_station(station: SpaceStation) -> None:
    status = "Operational" if station.is_operational else "Offline"
    print(
        f"ID: {station.station_id}\n"
        f"Name: {station.name}\n"
        f"Crew: {station.crew_size} people\n"
        f"Power: {station.power_level}%\n"
        f"Oxygen: {station.oxygen_level}%\n"
        f"Status: {status}"
    )


def try_station(data: dict[str, Any]) -> None:
    try:
        station = SpaceStation(**data)
    except ValidationError as error:
        print("Expected validation error:")
        for problem in error.errors():
            print(problem["msg"])
        return
    print("Valid station created:")
    show_station(station)


def main() -> None:
    valid_station: dict[str, Any] = {
        "station_id": "NCC-1701",
        "name": "USS Enterprise",
        "crew_size": 7,
        "power_level": 98.4,
        "oxygen_level": 99.1,
        "last_maintenance": "2266-09-08T08:00:00",
        "is_operational": True,
        "notes": "Five-year mission - Constitution class"
    }
    invalid_stations: dict[str, Any] = {**valid_station, "crew_size": 430}

    print("Space Station Data Validation")
    print("=" * 40)
    try_station(valid_station)
    print()
    print("=" * 40)
    try_station(invalid_stations)


if __name__ == "__main__":
    main()
