from fastapi import Depends, HTTPException, status
from typing import Annotated
from fastapi import Header
from fastapi.security import APIKeyHeader
from fastapi import HTTPException, status
from fastapi import FastAPI, Request
from chainlit.utils import mount_chainlit
import os
from pydantic import BaseModel
import firebase_admin
from firebase_admin import credentials, firestore


# Check that there's an API key for Gemini, else raise an error
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY is not set, get one at https://ai.google.dev/")

app = FastAPI()

mount_chainlit(app=app, target="chainlit_app.py", path="/chainlit")

#---------Firebase DB - private key JSON#---------
cred = credentials.Certificate(r'db/scheduling-sys-db-firebase.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

# Pydantic model for adding a new employee
class Employee(BaseModel):
    employee_id: str
    id: str
    name: str
    contact: str
    availability: str
    phone: str
    role: str
    
# Get all employees
@app.get("/employees")
async def get_employees():
    employees_ref = db.collection('Employees')
    docs = employees_ref.stream()

    employees = []
    for doc in docs:
        employees.append(doc.to_dict())

    return {"employees": employees}


# Add a new employee
@app.post("/employees")
async def add_employee(employee: Employee):
    doc_ref = db.collection('Employees').document(employee.employee_id)
    doc_ref.set({
        'employee_id': employee.id,
        'employee_name': employee.name,
        'employee_contact': employee.contact,
        'employee_availability': employee.availability,
        'employee_phone': employee.phone,
        'employee_role': employee.role  # Fixed: 'employee_email' to 'employee_role'
    })

    return {"message": f"Employee {employee.name} added successfully"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
