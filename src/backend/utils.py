# utils.py

from parsers import parsers
from models.schema import EmployeeScheduleSchema, WeekSchedule, DayShift
from typing import Dict

def parse_business_hours(user_input: str) -> Dict:
    """
    Parses user input to extract business hours using LangChain's Output Parser.
    """
    result = parsers["business_hours"].invoke({"query": user_input})
    return result

def parse_staff_requirement(user_input: str) -> Dict:
    """
    Parses user input to extract staff requirement using LangChain's Output Parser.
    """
    result = parsers["staff_requirement"].invoke({"query": user_input})
    return result

def parse_employee_details(user_input: str) -> Dict:
    """
    Parses user input to extract employee details using LangChain's Output Parser.
    """
    result = parsers["employee_details"].invoke({"query": user_input})
    return result

def create_default_schedule(staff_per_shift: int) -> EmployeeScheduleSchema:
    """
    Creates a default week schedule with the specified number of staff per shift.
    """
    day_shift = DayShift(morning=staff_per_shift, afternoon=staff_per_shift, night=staff_per_shift)
    week_schedule = WeekSchedule(days=[day_shift for _ in range(7)])
    return EmployeeScheduleSchema(week_schedule=week_schedule)
