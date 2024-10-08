from typing import List, Optional
from firebase_admin import credentials, firestore
from models.dbModels import Employee, Employer, Schedule, PredictedSchedule, EmployeeSchedule, WeeklyAvailability, TimeRange, Availability
from pathlib import Path
import firebase_admin

class FirestoreAPI:
    def __init__(self):
        cred = credentials.Certificate(Path(__file__).parent / 'scheduling-sys-db-firebase.json')
        try:
            firebase_admin.initialize_app(cred)
        except ValueError:
            # App already initialized, retrieve the existing app
            firebase_admin.get_app()
        self.db = firestore.client()

    # Employee methods
    def get_employees(self) -> List[Employee]:
        employees_ref = self.db.collection('Employees')
        docs = employees_ref.stream()
        return [Employee(**doc.to_dict()) for doc in docs]

    def add_employee(self, employee: Employee) -> Employee:
        doc_ref = self.db.collection('Employees').document(employee.employe_id)
        doc_ref.set(employee.model_dump())
        return employee

    def update_employee(self, employee_id: str, employee: Employee) -> Employee:
        doc_ref = self.db.collection('Employees').document(employee_id)
        doc_ref.update(employee.model_dump())
        return employee

    # Employer methods
    def get_employers(self) -> List[Employer]:
        employers_ref = self.db.collection('Employers')
        docs = employers_ref.stream()
        return [Employer(**doc.to_dict()) for doc in docs]

    def add_employer(self, employer: Employer) -> Employer:
        doc_ref = self.db.collection('Employers').document(employer.employer_id)
        doc_ref.set(employer.model_dump())
        return employer

    def update_employer(self, employer_id: str, employer: Employer) -> Employer:
        doc_ref = self.db.collection('Employers').document(employer_id)
        doc_ref.update(employer.model_dump())
        return employer

    # Schedule methods
    def get_schedules(self) -> List[Schedule]:
        schedules_ref = self.db.collection('Schedules')
        docs = schedules_ref.stream()
        return [Schedule(**doc.to_dict()) for doc in docs]

    def add_schedule(self, schedule: Schedule) -> Schedule:
        doc_ref = self.db.collection('Schedules').document(schedule.schedule_id)
        doc_ref.set(schedule.model_dump())
        return schedule

    def update_schedule(self, schedule_id: str, schedule: Schedule) -> Schedule:
        doc_ref = self.db.collection('Schedules').document(schedule_id)
        doc_ref.update(schedule.model_dump())
        return schedule

    # PredictedSchedule methods
    def add_predicted_schedule(self, predicted_schedule: PredictedSchedule) -> PredictedSchedule:
        doc_ref = self.db.collection('PredictedSchedules').document(predicted_schedule.schedule_id)
        doc_ref.set(predicted_schedule.model_dump())
        return predicted_schedule

    def get_predicted_schedules(self) -> List[PredictedSchedule]:
        predicted_schedules_ref = self.db.collection('PredictedSchedules')
        docs = predicted_schedules_ref.stream()
        return [PredictedSchedule(**doc.to_dict()) for doc in docs]