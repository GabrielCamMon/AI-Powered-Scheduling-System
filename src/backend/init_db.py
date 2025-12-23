"""
Init_db script for (optionally) resetting the database
but also generating a sample dataset using the models defined in dbModels.py
"""
from datetime import timedelta
from pathlib import Path

import firebase_admin
from firebase_admin import credentials, firestore
from models.dbModels import Employee, Employer, InputSchedule, AssignedSchedule, EmployeeSchedule, WeeklyAvailability, TimeRange, Availability
from datetime import datetime, timezone
import random
import uuid
cred = credentials.Certificate(Path(__file__).parent / 'db' / 'scheduling-sys-db-firebase.json')
firebase_admin.initialize_app(cred)
db = firestore.client()


def init_db(reset=False):
    # Get Firestore client
    db = firestore.client()

    # Reset the database
    if reset:
        # Delete all collections
        collections = ['Employees', 'Employers', 'Schedules', 'AssignedSchedules']
        for collection in collections:
            docs = db.collection(collection).get()
            for doc in docs:
                doc.reference.delete()

    # Initialize with sample data
    # Add 100 employees
    for i in range(1, 1001):
        employee = Employee(
            employer_id=f"EM{(i-1)//250 + 1}",
            employee_id=str(i),
            name=f"Employee {i}",
            contact=f"+1234567890{i:03d}",
            weekly_availability=[
                WeeklyAvailability(
                    time_range=TimeRange(
                        start_time=datetime.now(timezone.utc),
                        end_time=datetime.now(timezone.utc) + timedelta(days=7),
                        start_date=datetime.now(timezone.utc),
                        end_date=datetime.now(timezone.utc) + timedelta(days=7)
                    ),
                    availabilities=[
                        Availability(day=day, shift_availability=[bool(random.getrandbits(1)) for _ in range(3)])
                        for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
                    ]
                )
            ],
            phone=f"+1234567890{i:03d}",
            role="employee" if i % 10 != 0 else "manager"
        )
        db.collection('Employees').document(employee.employee_id).set(employee.model_dump())

    # Add 4 employers
    for i in range(1, 5):
        employer = Employer(
            employer_id=f"EM{i}",
            name=f"Employer {i}",
            contact=f"employer{i}@example.com"
        )
        db.collection('Employers').document(employer.employer_id).set(employer.model_dump())

    print("Database initialized with 100 employees and 4 employers.")



    # Add a sample schedule
    sample_schedule = InputSchedule(
        name="Sample Weekly Schedule",
        schedule_id=str(uuid.uuid4()),
        employer_id="EM1",
        start_date=datetime.now(timezone.utc) + timedelta(days=1),
        end_date=datetime.now(timezone.utc) + timedelta(days=8),
        start_shift=datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0),
        end_shift=datetime.now(timezone.utc).replace(hour=8, minute=0, second=0, microsecond=0),
        shift_duration="8h",
        shift_status="active",
        total_employees=25,
        repeat=True
    )
    db.collection('Schedules').document(sample_schedule.schedule_id).set(sample_schedule.model_dump())

    print("Added a sample schedule.")


    print("Database initialized with sample data.")


    # Add a sample schedule for employer 2 that is between 4am and 12pm
    sample_schedule = InputSchedule(
        name="Sample Schedule from 4am to 12pm",
        schedule_id=str(uuid.uuid4()),
        employer_id="EM2",
        start_date=datetime.now(timezone.utc) + timedelta(days=1),
        end_date=datetime.now(timezone.utc) + timedelta(days=8),
        start_shift=datetime.now(timezone.utc).replace(hour=4, minute=0, second=0, microsecond=0),
        end_shift=datetime.now(timezone.utc).replace(hour=12, minute=0, second=0, microsecond=0),
        shift_duration="8h",
        shift_status="active",
        total_employees=25,
        repeat=True
    )
    db.collection('Schedules').document(sample_schedule.schedule_id).set(sample_schedule.model_dump())

    print("Added a sample schedule from 4am to 12pm.")


    print("Database initialized with sample data.")






if __name__ == "__main__":
    # confirm if reset or no y/n
    reset = input("Do you want to reset the database? (y/n): ")
    if reset.lower() == "y":
        init_db(reset=True)
    else:
        init_db(reset=False)
