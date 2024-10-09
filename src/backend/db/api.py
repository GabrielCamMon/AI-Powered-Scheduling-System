from typing import List, Optional
from firebase_admin import credentials, firestore
from models.dbModels import Employee, Employer, InputSchedule, AssignedSchedule, EmployeeSchedule, WeeklyAvailability, TimeRange, Availability
from pathlib import Path
import firebase_admin


from typing import Optional, List
from models.dbModels import Employee

class EmployeesFilter:
    def __init__(
        self,
        employer_id: Optional[str] = None,
        name: Optional[str] = None,
        role: Optional[str] = None,
        phone: Optional[str] = None
    ):
        self.employer_id = employer_id
        self.name = name
        self.role = role
        self.phone = phone

    def apply(self, employees: List[Employee]) -> List[Employee]:
        filtered_employees = employees

        if self.employer_id:
            filtered_employees = [e for e in filtered_employees if e.employer_id == self.employer_id]
        
        if self.name:
            filtered_employees = [e for e in filtered_employees if self.name.lower() in e.name.lower()]
        
        if self.role:
            filtered_employees = [e for e in filtered_employees if e.role == self.role]
        
        if self.phone:
            filtered_employees = [e for e in filtered_employees if e.phone == self.phone]

        return filtered_employees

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
    def get_employees(self, filter_dict: Optional[EmployeesFilter] = None) -> List[Employee]:
        employees_ref = self.db.collection('Employees')
        
        # Fetch all employees first
        docs = employees_ref.stream()
        employees = [Employee(**doc.to_dict()) for doc in docs]
        
        # Apply the filter to the list of Employee objects
        if filter_dict:
            employees = filter_dict.apply(employees)
        
        return employees

    def add_employee(self, employee: Employee) -> Employee:
        doc_ref = self.db.collection('Employees').document(employee.employee_id)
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

    def get_schedules_by_employer_id(self, employer_id: str) -> List[InputSchedule]:
        schedules_ref = self.db.collection('Schedules').where('employer_id', '==', employer_id)
        docs = schedules_ref.stream()
        return [InputSchedule(**doc.to_dict()) for doc in docs]
    
    def get_schedule_by_id(self, schedule_id: str) -> InputSchedule:
        doc_ref = self.db.collection('Schedules').document(schedule_id)
        doc = doc_ref.get()
        if doc.exists:
            return InputSchedule(**doc.to_dict())
        return None

    def get_schedules(self) -> List[InputSchedule]:
        schedules_ref = self.db.collection('Schedules')
        docs = schedules_ref.stream()
        return [InputSchedule(**doc.to_dict()) for doc in docs]

    def add_schedule(self, schedule: InputSchedule) -> InputSchedule:
        doc_ref = self.db.collection('Schedules').document(schedule.schedule_id)
        doc_ref.set(schedule.model_dump())
        return schedule

    def update_schedule(self, schedule_id: str, schedule: InputSchedule) -> InputSchedule:
        doc_ref = self.db.collection('Schedules').document(schedule_id)
        doc_ref.update(schedule.model_dump())
        return schedule

    # AssignedSchedule methods
    def add_predicted_schedule(self, predicted_schedule: AssignedSchedule) -> AssignedSchedule:
        doc_ref = self.db.collection('AssignedSchedules').document(predicted_schedule.schedule_id)
        doc_ref.set(predicted_schedule.model_dump())
        return predicted_schedule

    def get_predicted_schedules(self) -> List[AssignedSchedule]:
        predicted_schedules_ref = self.db.collection('AssignedSchedules')
        docs = predicted_schedules_ref.stream()
        return [AssignedSchedule(**doc.to_dict()) for doc in docs]
    
    # Delete methods
    def delete_employee(self, employee_id: str) -> bool:
        doc_ref = self.db.collection('Employees').document(employee_id)
        doc = doc_ref.get()
        if doc.exists:
            doc_ref.delete()
            return True
        return False

    def delete_employer(self, employer_id: str) -> bool:
        doc_ref = self.db.collection('Employers').document(employer_id)
        doc = doc_ref.get()
        if doc.exists:
            doc_ref.delete()
            return True
        return False

    def delete_schedule(self, schedule_id: str) -> bool:
        doc_ref = self.db.collection('Schedules').document(schedule_id)
        doc = doc_ref.get()
        if doc.exists:
            doc_ref.delete()
            return True
        return False

    def delete_assigned_schedule(self, schedule_id: str) -> bool:
        doc_ref = self.db.collection('AssignedSchedules').document(schedule_id)
        doc = doc_ref.get()
        if doc.exists:
            doc_ref.delete()
            return True
        return False