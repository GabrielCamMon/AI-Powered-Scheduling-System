# models.py
from pydantic import BaseModel

class Employee(BaseModel):
    employee_id: str
    id: str
    name: str
    contact: str
    availability: str
    phone: str
    role: str

class Employer(BaseModel):
    employer_id: str
    name: str
    contact: str

class Schedule(BaseModel):
    schedule_id: str
    employer_id: str
    start_date: str
    end_date: str
    start_shift: str
    end_shift: str
    shift_duration: str
    shift_status: str
    total_employees: int
    repeat: bool
