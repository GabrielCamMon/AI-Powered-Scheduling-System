from fastapi import FastAPI, HTTPException
from typing import List
import os
import firebase_admin
from firebase_admin import credentials, firestore
from chainlit.utils import mount_chainlit
from models.dbModels import Employee, Employer, Schedule, PredictedSchedule, EmployeeSchedule, WeeklyAvailability, TimeRange, Availability
from pathlib import Path
from datetime import datetime, timezone, timedelta
import uuid
from new_ortools import ShiftScheduler
from db.api import FirestoreAPI

# Check that there's an API key for Gemini, else raise an error
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY is not set, get one at https://ai.google.dev/")

app = FastAPI()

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

# Employer Endpoints
@app.get("/employers", response_model=List[Employer])
async def get_employers():
    return db_api.get_employers()

@app.post("/employers", response_model=Employer)
async def add_employer(employer: Employer):
    return db_api.add_employer(employer)

# Schedule Endpoints
@app.get("/schedules", response_model=List[Schedule])
async def get_schedules():
    return db_api.get_schedules()

@app.post("/schedules", response_model=Schedule)
async def add_schedule(schedule: Schedule):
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
@app.put("/schedules/{schedule_id}", response_model=Schedule)
async def update_schedule(schedule_id: str, schedule: Schedule):
    return db_api.update_schedule(schedule_id, schedule)

# Schedule Generation Endpoint
@app.post("/generate-schedule", response_model=PredictedSchedule)
async def generate_schedule(schedule: Schedule):
    # Generate a new UUID for the schedule_id if not provided
    if not schedule.schedule_id:
        schedule.schedule_id = str(uuid.uuid4())
    
    # Save the input schedule to the database
    db_api.add_schedule(schedule)
    
    # Generate schedule using ortools
    scheduler = ShiftScheduler(db_api.get_employees())
    generated_schedule = scheduler.create_shift_schedule()
    
    # Create a PredictedSchedule object
    predicted_schedule = PredictedSchedule(
        employer_id=schedule.employer_id,
        schedule_id=schedule.schedule_id,
        employee_schedules=generated_schedule
    )
    
    # Save the predicted schedule to the database
    db_api.add_predicted_schedule(predicted_schedule)
    
    return predicted_schedule

# Main function to run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
