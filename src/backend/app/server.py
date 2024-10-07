from fastapi import FastAPI, HTTPException
from typing import List
import os
import firebase_admin
from firebase_admin import credentials, firestore
from chainlit.utils import mount_chainlit
from models.dbModels import Employee, Employer, Schedule  # Import models here
from pathlib import Path
# Check that there's an API key for Gemini, else raise an error
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY is not set, get one at https://ai.google.dev/")

app = FastAPI()

mount_chainlit(app=app, target="chainlit_app.py", path="/chainlit")

# Firebase DB - private key JSON

cred = credentials.Certificate(Path(__file__).parent.parent / 'db' / 'scheduling-sys-db-firebase.json')
firebase_admin.initialize_app(cred)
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


from models.dbModels import Schedule
import uuid

# Schedule Generation Endpoint
@app.post("/generate-schedule", response_model=Schedule)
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
    doc_ref.set(schedule.model_dump())

    # save the predicted schedule to the database
    # todo
    
    return schedule


# Main function to run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
