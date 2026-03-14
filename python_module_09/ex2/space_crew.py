from pydantic import BaseModel, Field, ValidationError, model_validator
from typing import List
from datetime import datetime
from enum import Enum


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def check_mission_rules(self):
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        capitan_count = 0
        comm_count = 0
        for item in self.crew:
            if item.rank.value == "commander":
                comm_count += 1
            if item.rank.value == "captain":
                capitan_count += 1

        if not capitan_count and not comm_count:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
                )

        if self.duration_days > 365:
            experienced = []
            for member in self.crew:
                if member.years_experience >= 5:
                    experienced.append(member)

            if len(experienced) < len(self.crew) / 2:
                raise ValueError("Long missions require at least"
                                 " 50% experienced crew (5+ years)")

        for item in self.crew:
            if not item.is_active:
                raise ValueError("All crew members must be active")

        return self


def main():
    print("Space Mission Crew Validation")
    print("=========================================")

    try:
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            budget_millions=2500.0,
            crew=[
                CrewMember(
                    member_id="C01",
                    name="Sarah Connor",
                    rank=Rank.commander,
                    age=45,
                    specialization="Mission Command",
                    years_experience=15
                ),
                CrewMember(
                    member_id="C02",
                    name="John Smith",
                    rank=Rank.lieutenant,
                    age=34,
                    specialization="Navigation",
                    years_experience=6
                ),
                CrewMember(
                    member_id="C03",
                    name="Alice Johnson",
                    rank=Rank.officer,
                    age=29,
                    specialization="Engineering",
                    years_experience=5
                ),
            ]
        )

        print("Valid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for item in mission.crew:
            print(f"- {item.name} ({item.rank.value})"
                  f" - {item.specialization}")

    except ValidationError as e:
        print("Validation Error:")
        print(e.errors()[0]['msg'])

    print()
    print("=========================================")

    try:
        invalid_mission = SpaceMission(
            mission_id="M2024_IN",
            mission_name="Invalid_mission",
            destination="Jupiter",
            launch_date=datetime.now(),
            duration_days=100,
            budget_millions=500.0,
            crew=[
                CrewMember(
                    member_id="CM001",
                    name="Sarah Williams",
                    rank=Rank.officer,
                    age=30,
                    specialization="Engineering",
                    years_experience=2
                )
            ]
        )

        print("Valid mission created:")
        print(f"Mission: {invalid_mission.mission_name}")
        print(f"ID: {invalid_mission.mission_id}")
        print(f"Destination: {invalid_mission.destination}")
        print(f"Duration: {invalid_mission.duration_days} days")
        print(f"Budget: ${invalid_mission.budget_millions}M")
        print(f"Crew size: {len(invalid_mission.crew)}")
        print("Crew members:")
        for item in invalid_mission.crew:
            print(f"- {item.name} ({item.rank.value})"
                  f" - {item.specialization}")

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()
