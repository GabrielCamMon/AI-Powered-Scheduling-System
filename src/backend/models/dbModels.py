# models.py
from typing import List, Optional, Dict, Any
from datetime import datetime, date
from pydantic import BaseModel
from enum import Enum
class TimeRange(BaseModel):
    start_time: datetime  # UTC ISO String
    end_time: datetime    # UTC ISO String
    start_date: datetime  # Start date of the time range
    end_date: datetime    # End date of the time range

class Availability(BaseModel):
    day: str  # e.g., "Monday"
    shift_availability: List[bool]  # List of booleans for each shift type

class WeeklyAvailability(BaseModel):
    time_range: TimeRange
    availabilities: List[Availability]

class Employee(BaseModel):
    employer_id: str
    employee_id: str
    name: str
    contact: str
    weekly_availability: List[WeeklyAvailability]  # List of weekly availabilities
    phone: str
    role: str

class Employer(BaseModel):
    employer_id: str
    name: str
    contact: str

class InputSchedule(BaseModel):
    name: str
    schedule_id: str
    employer_id: str
    start_date: datetime
    end_date: datetime
    start_shift: datetime
    end_shift: datetime
    shift_duration: str
    shift_status: str
    total_employees: int
    repeat: bool

class Shift(BaseModel):
    date: str
    start_time: datetime
    end_time: datetime


class EmployeeSchedule(BaseModel):
    employee_id: str
    weekly_shifts: List[WeeklyAvailability] # a 1 means that the employee is scheduled for that shift


class AssignedSchedule(BaseModel):
    employer_id: str
    name: str
    schedule_id: str
    employee_schedules: Any#List[EmployeeSchedule]

class CreateEvent(BaseModel):
    type: str  # e.g., "create"
    data_type: str  # e.g., "Employee"
    data: Dict[str, Any]  # Data of the model