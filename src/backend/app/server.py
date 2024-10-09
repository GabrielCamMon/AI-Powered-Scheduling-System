from fastapi import FastAPI, HTTPException
from typing import List
import os
import firebase_admin
from firebase_admin import credentials, firestore
from chainlit.utils import mount_chainlit
from models.dbModels import Employee, Employer, InputSchedule, AssignedSchedule, EmployeeSchedule, WeeklyAvailability, TimeRange, Availability
from pathlib import Path
from datetime import datetime, timezone, timedelta
import uuid
from db.api import FirestoreAPI, EmployeesFilter
from fastapi.middleware.cors import CORSMiddleware
from app_ortools import ShiftScheduler

# Check that there's an API key for Gemini, else raise an error
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY is not set, get one at https://ai.google.dev/")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Add your frontend URL here
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# mount_chainlit(app=app, target="chainlit_app.py", path="/chainlit")
mount_chainlit(app=app, target="chainlit_tools_app.py", path="/chainlit-tool")

# Initialize FirestoreAPI
db_api = FirestoreAPI()

# Employee Endpoints
@app.get("/employees", response_model=List[Employee])
async def get_employees():
    return db_api.get_employees()

@app.post("/employees", response_model=Employee)
async def add_employee(employee: Employee):
    return db_api.add_employee(employee)

# get all employer employees
@app.get("/employees/employer/{employer_id}", response_model=List[Employee])
async def get_employees_by_employer_id(employer_id: str):
    return db_api.get_employees(EmployeesFilter(employer_id=employer_id))

# Employer Endpoints
@app.get("/employers", response_model=List[Employer])
async def get_employers():
    return db_api.get_employers()

@app.post("/employers", response_model=Employer)
async def add_employer(employer: Employer):
    return db_api.add_employer(employer)

@app.get("/schedules/{employer_id}", response_model=List[InputSchedule])
async def get_schedules_by_employer_id(employer_id: str):
    return db_api.get_schedules_by_employer_id(employer_id)

# Schedule Endpoints
@app.get("/schedules", response_model=List[InputSchedule])
async def get_schedules():
    return db_api.get_schedules()

@app.post("/schedules")
async def add_schedule(schedule: InputSchedule) -> InputSchedule:
    return db_api.add_schedule(schedule)

# Employee PUT Endpoint
@app.put("/employees/{employee_id}", response_model=Employee)
async def update_employee(employee_id: str, employee: Employee):
    return db_api.update_employee(employee_id, employee)

# Employer PUT Endpoint
@app.put("/employers/{employer_id}", response_model=Employer)
async def update_employer(employer_id: str, employer: Employer):
    return db_api.update_employer(employer_id, employer)

# Schedule PUT Endpoint
@app.put("/schedules/{schedule_id}", response_model=InputSchedule)
async def update_schedule(schedule_id: str, schedule: InputSchedule):
    return db_api.update_schedule(schedule_id, schedule)

# Schedule Generation Endpoint
@app.post("/generate-schedule", response_model=AssignedSchedule)
async def generate_schedule(schedule_id: str) -> AssignedSchedule:

    # validate the schedule (so it exists in the database)
    found_schedule = db_api.get_schedule_by_id(schedule_id)
    
    # check if the schedule is valid (so it exists in the database)
    if not found_schedule:
        raise HTTPException(status_code=400, detail="Valid Schedule ID is required")

    # Generate schedule using ShiftScheduler
    employees = db_api.get_employees(EmployeesFilter(employer_id=found_schedule.employer_id))
    employees = [employee.model_dump() for employee in employees]

    scheduler = ShiftScheduler(
        employees,
        start_date=found_schedule.start_date,
        end_date=found_schedule.end_date,
        shift_duration_hours=found_schedule.shift_duration,
        total_employees=len(employees)
    )

    # get the weekly availability of all employees
    generated_schedule = scheduler.create_shift_schedule()
    
    # Create a AssignedSchedule object
    predicted_schedule = AssignedSchedule(
        employer_id=found_schedule.employer_id,
        schedule_id=found_schedule.schedule_id,
        name="Generated | " + found_schedule.name,
        employee_schedules=generated_schedule
    )
    
    # Save the predicted schedule to the database
    db_api.add_predicted_schedule(predicted_schedule)
    
    return predicted_schedule


# Delete Endpoints
@app.delete("/employees/{employee_id}")
async def delete_employee(employee_id: str):
    return db_api.delete_employee(employee_id)

@app.delete("/employers/{employer_id}")
async def delete_employer(employer_id: str):
    return db_api.delete_employer(employer_id)

@app.delete("/schedules/{schedule_id}")
async def delete_schedule(schedule_id: str):
    return db_api.delete_schedule(schedule_id)

@app.delete("/assigned-schedules/{schedule_id}")
async def delete_assigned_schedule(schedule_id: str):
    return db_api.delete_assigned_schedule(schedule_id)


# Main function to run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
