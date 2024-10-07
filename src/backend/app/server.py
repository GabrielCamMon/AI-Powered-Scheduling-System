from fastapi import FastAPI, HTTPException
from typing import List
import os
import firebase_admin
from firebase_admin import credentials, firestore
from chainlit.utils import mount_chainlit
from models.dbModels import Employee, Employer, Schedule, PredictedSchedule, EmployeeSchedule, WeeklyAvailability, TimeRange, Availability  # Import models here
from pathlib import Path
from datetime import datetime, timezone, timedelta
import uuid
import random

# Check that there's an API key for Gemini, else raise an error
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY is not set, get one at https://ai.google.dev/")

app = FastAPI()

# mount_chainlit(app=app, target="chainlit_app.py", path="/chainlit")
mount_chainlit(app=app, target="chainlit_tools_app.py", path="/chainlit-tool")

# Firebase DB - private key JSON

cred = credentials.Certificate(Path(__file__).parent.parent / 'db' / 'scheduling-sys-db-firebase.json')
try:
    firebase_admin.initialize_app(cred)
except ValueError:
    # App already initialized, retrieve the existing app
    firebase_admin.get_app()
db = firestore.client()

# Employee Endpoints
@app.get("/employees", response_model=List[Employee])
async def get_employees():
    employees_ref = db.collection('Employees')
    docs = employees_ref.stream()
    employees = [Employee(**doc.to_dict()) for doc in docs]
    return employees

@app.post("/employees", response_model=Employee)
async def add_employee(employee: Employee):
    doc_ref = db.collection('Employees').document(employee.employee_id)
    doc_ref.set(employee.model_dump())
    return employee

# Employer Endpoints
@app.get("/employers", response_model=List[Employer])
async def get_employers():
    employers_ref = db.collection('Employers')
    docs = employers_ref.stream()
    employers = [Employer(**doc.to_dict()) for doc in docs]
    return employers

@app.post("/employers", response_model=Employer)
async def add_employer(employer: Employer):
    doc_ref = db.collection('Employers').document(employer.employer_id)
    doc_ref.set(employer.model_dump())
    return employer

# Schedule Endpoints
@app.get("/schedules", response_model=List[Schedule])
async def get_schedules():
    schedules_ref = db.collection('Schedules')
    docs = schedules_ref.stream()
    schedules = [Schedule(**doc.to_dict()) for doc in docs]
    return schedules

@app.post("/schedules", response_model=Schedule)
async def add_schedule(schedule: Schedule):
    doc_ref = db.collection('Schedules').document(schedule.schedule_id)
    doc_ref.set(schedule.model_dump())
    return schedule

# Employee PUT Endpoint
@app.put("/employees/{employee_id}", response_model=Employee)
async def update_employee(employee_id: str, employee: Employee):
    doc_ref = db.collection('Employees').document(employee_id)
    doc_ref.update(employee.model_dump())
    return employee

# Employer PUT Endpoint
@app.put("/employers/{employer_id}", response_model=Employer)
async def update_employer(employer_id: str, employer: Employer):
    doc_ref = db.collection('Employers').document(employer_id)
    doc_ref.update(employer.model_dump())
    return employer

# Schedule PUT Endpoint
@app.put("/schedules/{schedule_id}", response_model=Schedule)
async def update_schedule(schedule_id: str, schedule: Schedule):
    doc_ref = db.collection('Schedules').document(schedule_id)
    doc_ref.update(schedule.model_dump())
    return schedule


# Schedule Generation Endpoint
@app.post("/generate-schedule", response_model=PredictedSchedule)
async def generate_schedule(schedule: Schedule):
    # Here you would implement the logic to generate a schedule
    # This function now takes a Schedule object as input
    
    # Generate a new UUID for the schedule_id if not provided
    if not schedule.schedule_id:
        schedule.schedule_id = str(uuid.uuid4())
    
    # You might want to add some validation or processing here
    # For example, calculating total_employees based on the schedule details
    
    # Save the generated schedule to the database
    doc_ref = db.collection('Schedules').document(schedule.schedule_id)

    # save the predicted schedule to the database
    

    # Generate a dummy generated schedule for 2 weeks ahead
    start_date = datetime.now(timezone.utc)
    end_date = start_date + timedelta(days=14)
    
    # Create dummy employee schedules
    employee_schedules = []
    for i in range(3):  # Assuming 3 employees for this example
        weekly_shifts = []
        for week in range(2):  # 2 weeks
            availabilities = []
            for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]:
                shift_availability = [random.choice([True, False]) for _ in range(3)]  # 3 shifts per day
                availabilities.append(Availability(day=day, shift_availability=shift_availability))
            
            weekly_shifts.append(WeeklyAvailability(
                time_range=TimeRange(
                    start_time=start_date + timedelta(weeks=week),
                    end_time=start_date + timedelta(weeks=week+1),
                    start_date=start_date + timedelta(weeks=week),
                    end_date=start_date + timedelta(weeks=week+1)
                ),
                availabilities=availabilities
            ))
        
        employee_schedules.append(EmployeeSchedule(
            employee_id=f"E{i+1}",
            weekly_shifts=weekly_shifts
        ))
    
    predicted_schedule = PredictedSchedule(
        employer_id=schedule.employer_id,
        schedule_id=schedule.schedule_id,
        employee_schedules=employee_schedules
    )
    
    return predicted_schedule


# Main function to run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
