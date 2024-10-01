# models.py

from pydantic import BaseModel, Field
from typing import List

class DayShift(BaseModel):
    morning: int = Field(..., ge=0, le=1)
    afternoon: int = Field(..., ge=0, le=1)
    night: int = Field(..., ge=0, le=1)

    @property
    def availability(self):
        return {
            (1, 0, 0): "Available",
            (0, 1, 0): "Maybe",
            (0, 0, 1): "Not Available"
        }.get(tuple(self.dict().values()), "Invalid")

class WeekSchedule(BaseModel):
    days: List[DayShift] = Field(..., min_items=7, max_items=7)

class EmployeeScheduleSchema(BaseModel):
    week_schedule: WeekSchedule
    employees: List[dict] = Field(default_factory=list)  # Added to include employee details
