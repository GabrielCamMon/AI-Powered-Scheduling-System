"""
Init_db script for (optionalliy) resetting the database
but also generating a sample dataset using the models defined in dbModels.py
"""
from datetime import timedelta
from pathlib import Path

import firebase_admin
from firebase_admin import credentials, firestore
from models.dbModels import Employee, Employer, Shift, Schedule, PredictedSchedule, EmployeeSchedule, WeeklyAvailability, TimeRange, Availability
from datetime import datetime, timezone


cred = credentials.Certificate(Path(__file__).parent / 'db' / 'scheduling-sys-db-firebase.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# Example of how to represent the sample dataset
# employee_availability = [
#     Availability(day="Monday", shift_availability=[True, False, True]),
#     Availability(day="Tuesday", shift_availability=[False, False, False]),
#     Availability(day="Wednesday", shift_availability=[False, False, True]),
#     Availability(day="Thursday", shift_availability=[False, False, True]),
#     Availability(day="Friday", shift_availability=[False, True, True]),
#     Availability(day="Saturday", shift_availability=[False, True, True]),
#     Availability(day="Sunday", shift_availability=[True, False, False]),
# ]

# # Example of how to represent the sample dataset for a week
# weekly_availability = WeeklyAvailability(
#     time_range=TimeRange(start_date=date(2023, 10, 1), end_date=date(2023, 10, 7)),
#     availabilities=[
#         Availability(day="Monday", shift_availability=[True, False, True]),
#         Availability(day="Tuesday", shift_availability=[False, False, False]),
#         Availability(day="Wednesday", shift_availability=[False, False, True]),
#         Availability(day="Thursday", shift_availability=[False, False, True]),
#         Availability(day="Friday", shift_availability=[False, True, True]),
#         Availability(day="Saturday", shift_availability=[False, True, True]),
#         Availability(day="Sunday", shift_availability=[True, False, False]),
#     ]
# )

# Assigning the weekly availability to an employee
# employee = Employee(
#     employee_id="123",
#     id="emp_123",
#     name="John Doe",
#     contact="john.doe@example.com",
#     weekly_availability=[weekly_availability],
#     phone="123-456-7890",
#     role="Developer"
# )


def init_db(reset=False):
    # Get Firestore client
    db = firestore.client()

    # Reset the database
    if reset:
        # Delete all collections
        collections = ['Employees', 'Employers', 'Schedules', 'PredictedSchedules']
        for collection in collections:
            docs = db.collection(collection).get()
            for doc in docs:
                doc.reference.delete()

    # Initialize with sample data
    # Add a sample employee
    employee = Employee(
        employee_id="E1",
        id="1",
        name="Redhwan",
        contact="+46766952141",
        weekly_availability=[
            WeeklyAvailability(
                time_range=TimeRange(
                    start_time=datetime.now(timezone.utc),
                    end_time=datetime.now(timezone.utc),
                    start_date=datetime.now(timezone.utc),
                    end_date=datetime.now(timezone.utc) + timedelta(days=7)
                ),
                availabilities=[
                    Availability(day="Monday", shift_availability=[True, False, True]),
                    Availability(day="Tuesday", shift_availability=[False, False, False]),
                    Availability(day="Wednesday", shift_availability=[False, False, True]),
                    Availability(day="Thursday", shift_availability=[False, False, True]),
                    Availability(day="Friday", shift_availability=[False, True, True]),
                    Availability(day="Saturday", shift_availability=[False, True, True]),
                    Availability(day="Sunday", shift_availability=[True, False, False]),
                ]
            )
        ],
        phone="+46766952141",
        role="manager"
    )

    # Add the employee to Firestore
    db.collection('Employees').document(employee.employee_id).set(employee.model_dump())

    # Add a sample employer
    employer = Employer(
        employer_id="EM1",
        name="Sample Employer",
        contact="employer@example.com"
    )

    # Add the employer to Firestore
    db.collection('Employers').document(employer.employer_id).set(employer.model_dump())

    # Add a sample schedule
    schedule = Schedule(
        schedule_id="S1",
        employer_id=employer.employer_id,
        start_date=str(datetime.now(timezone.utc)),
        end_date=str(datetime.now(timezone.utc) + timedelta(days=7)),
        start_shift="09:00",
        end_shift="17:00",
        shift_duration="8h",
        shift_status="pending",
        total_employees=1,
        repeat=False
    )

    # Add the schedule to Firestore
    db.collection('Schedules').document(schedule.schedule_id).set(schedule.model_dump())


    # add an example of predicted schedule
    predicted_schedule = PredictedSchedule(
        employer_id=employer.employer_id,
        schedule_id=schedule.schedule_id,
        employee_schedules=[
            EmployeeSchedule(
                employee_id=employee.employee_id,
                weekly_shifts=[WeeklyAvailability(
                    time_range=TimeRange(
                        start_time=datetime.now(timezone.utc),
                        end_time=datetime.now(timezone.utc),
                        start_date=datetime.now(timezone.utc),
                        end_date=datetime.now(timezone.utc) + timedelta(days=7)
                    ),
                    availabilities=[
                        Availability(day="Monday", shift_availability=[True, False, True]),
                        Availability(day="Tuesday", shift_availability=[False, False, False]),
                        Availability(day="Wednesday", shift_availability=[False, False, True]),
                        Availability(day="Thursday", shift_availability=[False, False, True]),
                        Availability(day="Friday", shift_availability=[False, True, True]),
                        Availability(day="Saturday", shift_availability=[False, True, True]),
                        Availability(day="Sunday", shift_availability=[True, False, False]),
                    ]
                )]
            )
        ]
    )

    print("Database initialized with sample data.")


if __name__ == "__main__":
    # confirm if reset or no y/n
    reset = input("Do you want to reset the database? (y/n): ")
    if reset == "y":
        init_db(reset=True)
    else:
        init_db(reset=False)
