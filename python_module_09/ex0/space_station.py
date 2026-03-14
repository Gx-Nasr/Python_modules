from pydantic import BaseModel, Field, ValidationError
from typing import Optional
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime = Field(default_factory=datetime.now)
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")

    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3
        )

        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")

        print("Status: ", end="")
        if station.is_operational:
            print("Operational")
        else:
            print("Not Operational")

    except ValidationError as e:
        print(e.errors()[0]["msg"])

    print()
    print("========================================")

    try:
        invalid_dtation = SpaceStation(
            station_id="LGW125",
            name="Titan Mining Outpost",
            crew_size=25,
            power_level=70.0,
            oxygen_level=80.0,
        )

        print("Valid station created:")
        print(f"ID: {invalid_dtation.station_id}")
        print(f"Name: {invalid_dtation.name}")
        print(f"Crew: {invalid_dtation.crew_size} people")
        print(f"Power: {invalid_dtation.power_level}%")
        print(f"Oxygen: {invalid_dtation.oxygen_level}%")

        print("Status: ", end="")
        if invalid_dtation.is_operational:
            print("Operational")
        else:
            print("Not Operational")
        print()

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()
