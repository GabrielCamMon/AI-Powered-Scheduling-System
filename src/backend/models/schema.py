# models.py

from pydantic import BaseModel, Field, validator
from typing import List, Optional

class BusinessHours(BaseModel):
    days: Optional[str] = Field(None, description="Days of operation, e.g., Mon-Sun")
    opening_time: Optional[str] = Field(None, description="Opening time in HH:MM format, e.g., 11:00")
    closing_time: Optional[str] = Field(None, description="Closing time in HH:MM format, e.g., 22:00")

class StaffRequirement(BaseModel):
    staff_per_shift: Optional[int] = Field(None, description="Number of staff required per shift")

class EmployeeDetails(BaseModel):
    name: Optional[str] = Field(None, description="Full name of the employee")
    role: Optional[str] = Field(None, description="Role or position of the employee")
    availability: Optional[str] = Field(None, description="Availability status (e.g., Available, Maybe, Not Available)")

class OnboardingData(BaseModel):
    business_hours: BusinessHours = Field(default_factory=BusinessHours)
    staff_requirement: StaffRequirement = Field(default_factory=StaffRequirement)
    employees: List[EmployeeDetails] = Field(default_factory=list)

    def get_missing_fields(self):
        missing = []
        if not self.business_hours.days:
            missing.append('business_hours.days')
        if not self.business_hours.opening_time:
            missing.append('business_hours.opening_time')
        if not self.business_hours.closing_time:
            missing.append('business_hours.closing_time')
        if not self.staff_requirement.staff_per_shift:
            missing.append('staff_requirement.staff_per_shift')
        # We can decide how many employees are required; for now, we'll just check if at least one employee is added
        if not self.employees:
            missing.append('employees')
        else:
            for i, employee in enumerate(self.employees):
                if not employee.name:
                    missing.append(f'employees[{i}].name')
                if not employee.role:
                    missing.append(f'employees[{i}].role')
                if not employee.availability:
                    missing.append(f'employees[{i}].availability')
        return missing
