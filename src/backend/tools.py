from enum import Enum
from langchain_core.tools import BaseTool
from google.cloud import firestore
from pydantic import BaseModel, Field
from typing import Any, Dict, Optional, List
from langchain_core.tools import ToolException  # Adjust the import path as necessary
from langchain.callbacks.manager import (
    AsyncCallbackManagerForToolRun,
    CallbackManagerForToolRun,
)
from typing import Type
from models.dbModels import Employee, Employer, InputSchedule, AssignedSchedule  # Importing data models
from firebase_admin import credentials, firestore
from pathlib import Path
import firebase_admin
from db.api import FirestoreAPI
import pandas as pd
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from typing import List
from models.dbModels import WeeklyAvailability, Availability, TimeRange


from datetime import timezone, datetime, timedelta
cred = credentials.Certificate(Path(__file__).parent / 'db' / 'scheduling-sys-db-firebase.json')
try:
    firebase_admin.initialize_app(cred)
except ValueError:
    # App already initialized, retrieve the existing app
    firebase_admin.get_app()
db = firestore.client()


# Initialize the language model
llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", )




class FirestoreBaseTool:
    """Base tool for interacting with Firestore."""

    @staticmethod
    async def _query_firestore(collection: str, field: str, value: Any) -> Dict[str, Any]:
        try:
            docs = db.collection(collection).where(field, "==", value).stream()
            result = {}
            for doc in docs:
                result[doc.id] = doc.to_dict()
            return result
        except Exception as e:
            raise ToolException(f"Failed to query Firestore: {e}")
        
    @staticmethod
    def _query_firestore_sync(collection: str, field: str, value: Any) -> Dict[str, Any]:
        try:
            docs = db.collection(collection).where(field, "==", value).stream()
            result = {}
            for doc in docs:
                result[doc.id] = doc.to_dict()
            return result
        except Exception as e:
            raise ToolException(f"Failed to query Firestore: {e}")

    @staticmethod
    async def _create_firestore(collection: str, data: Dict[str, Any]) -> bool:
        try:
            print("DATA FOR CREATE")
            print(data)
            doc_ref = db.collection(collection).document(data.get("id"))
            doc_ref.set(data)

            return True
        except Exception as e:
            raise ToolException(f"Failed to create document in Firestore: {e}")

    @staticmethod
    async def _read_firestore(collection: str, doc_id: str) -> Dict[str, Any]:
        try:
            doc = db.collection(collection).document(doc_id).get()
            if doc.exists:
                return doc.to_dict()
            else:
                raise ToolException(f"Document with ID '{doc_id}' does not exist in '{collection}'.")
        except Exception as e:
            raise ToolException(f"Failed to read document from Firestore: {e}")

    @staticmethod
    async def _delete_firestore(collection: str, doc_id: str) -> bool:
        try:
            db.collection(collection).document(doc_id).delete()
            return True
        except Exception as e:
            raise ToolException(f"Failed to delete document from Firestore: {e}")


from app_ortools import ShiftScheduler
from typing import List, Dict, Any
from pydantic import BaseModel, Field


# since we can't have a Dict[str, Any] in the args_schema, we need to have a custom tool for generating the schedule
# create a schema for that input instead

class GenerateScheduleInput(BaseModel):
    employer_id: str = Field(..., description="ID of the employer to generate the schedule for")
    start_date: str = Field(..., description="Start date of the schedule, probably fetched from a schedule object")
    end_date: str = Field(..., description="End date of the schedule, probably fetched from a schedule object")
    shift_duration_hours: int = Field(..., description="Duration of each shift in hours")
    total_employees: int = Field(..., description="Total number of employees to be scheduled")
class GenerateScheduleTool(BaseTool):
    name: str = "generate_schedule_tool"
    description: str = "Generate a shift schedule for employees based on their availability"
    args_schema: Type[BaseModel] = GenerateScheduleInput

    def _run(self, employer_id: str, start_date: datetime, end_date: datetime, 
             shift_duration_hours: int, total_employees: int) -> List[str]:
        
        
        print(f"start_date: {start_date}, end_date: {end_date}")
        # fetch all employees from db using the employer_id from the input
        employees = FirestoreBaseTool._query_firestore_sync("Employees", "employer_id", employer_id)

        # convert employees to a list of Employee objects
        employees = [employee for employee in employees.values()]

        # Ensure start_date and end_date are in the correct format
        start_date_formatted = datetime.fromisoformat(start_date) if isinstance(start_date, str) else start_date
        end_date_formatted = datetime.fromisoformat(end_date) if isinstance(end_date, str) else end_date


        print(f"length of employees: {len(employees)}")
        # print first employee
        print(f"first employee: {employees[0]}")
        # get the employees from the database
        scheduler = ShiftScheduler(employees, start_date_formatted, end_date_formatted, shift_duration_hours, 
                                   total_employees)
        schedule = scheduler.create_shift_schedule()
        return schedule

    async def _arun(self, employer_id: str, start_date: datetime, end_date: datetime, 
                    shift_duration_hours: int, total_employees: int) -> List[str]:
        return self._run(employer_id, start_date, end_date, shift_duration_hours, 
                         total_employees)

class EmployeeCreationInput(BaseModel):
    id: str = Field(description="Internal ID for the employee.")
    name: str = Field(description="Name of the employee.")
    contact: str = Field(description="Contact information of the employee.")
    employer_id: str = Field(description="ID of the employer associated with the employee.")
    # weekly_availability: List[WeeklyAvailability] = Field(
    #     description="Weekly availability details of the employee. E.g. the time range is from 9:00 to 17:00, and the availability is [True, False, True] (3 shifts), meaning the employee is available on Monday, Wednesday and Friday from 9:00 to 17:00."
    # )
    phone: str = Field(description="Phone number of the employee.")
    role: str = Field(description="Role of the employee within the organization.")

class EmployeesReadInput(BaseModel):
    field: str = Field(description="Field to query in the Employees collection.")
    value: str = Field(description="Value to match in the specified field.")

class EmployersReadInput(BaseModel):
    field: str = Field(description="Field to query in the Employers collection. Such as 'name', 'contact', 'employer_id' etc")
    value: str = Field(description="Value to match in the specified field.")


class EmployeesDeleteInput(BaseModel):
    name: str = Field(description="Name of the employee to delete.")

class EmployerDeleteInput(BaseModel):
    name: str = Field(description="Name of the employer to delete.")

class EmployerCreationInput(BaseModel):
    employer_id: str = Field(description="Unique identifier for the employer.")
    id: str = Field(description="Internal ID for the employer.")
    name: str = Field(description="Name of the employer.")
    contact: str = Field(description="Contact information of the employer.")

class SchedulesReadInput(BaseModel):
    field: str = Field(description="Field to query in the Schedules collection. E.g. employer_id, schedule_id")
    value: str = Field(description="Value to match in the specified field.")

class ScheduleCreationInput(BaseModel):
    schedule_id: str = Field(description="Unique identifier for the schedule.")
    id: str = Field(description="Internal ID for the schedule.")
    employee_id: str = Field(description="ID of the employee associated with the schedule.")
    employer_id: str = Field(description="ID of the employer associated with the schedule.")
    
class ScheduleDeleteInput(BaseModel):
    name: str = Field(description="Name of the schedule to delete.")
class AssignedSchedulesReadInput(BaseModel):
    field: str = Field(description="Field to query in the AssignedSchedules collection.")
    value: str = Field(description="Value to match in the specified field.")

class AssignedScheduleCreationInput(BaseModel):
    predicted_schedule_id: str = Field(description="Unique identifier for the predicted schedule.")
    id: str = Field(description="Internal ID for the predicted schedule.")
    employee_id: str = Field(description="ID of the employee associated with the predicted schedule.")
    employer_id: str = Field(description="ID of the employer associated with the predicted schedule.")

class AssignedScheduleDeleteInput(BaseModel):
    name: str = Field(description="Name of the predicted schedule to delete.")

class EmployeesReadTool(BaseTool):
    """Tool to read data from the Employees collection in Firestore."""

    name: str = "EmployeesReadTool"
    description: str = (
        "A tool to query the Employees collection in Google Firestore. "
        "Use this tool to retrieve employee documents based on specific fields."
    )
    args_schema: Type[BaseModel] = EmployeesReadInput
    return_direct: bool = False

    async def _run(
        self, field: str, value: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        return await FirestoreBaseTool._query_firestore("Employees",  field, value)

    async def _arun(
        self, field: str, value: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(field, value, run_manager)

class EmployeesWriteTool(BaseTool):
    """Tool to create new employee documents in Firestore."""

    name: str = "EmployeesWriteTool"
    description: str = (
        "A tool to create new documents in the Employees collection in Google Firestore. "
        "Use this tool to add new employees by providing complete employee data."
    )
    args_schema: Type[BaseModel] = EmployeeCreationInput
    return_direct: bool = False

    async def _run(
        self, id: str, name: str, contact: str, phone: str, role: str, employer_id: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        
        # randomly generate the weekly availabilities
        weekly_availability = []

        day_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        for i in range(7):
            weekly_availability.append(WeeklyAvailability(
                time_range=TimeRange(
                        start_time=datetime.now(timezone.utc),
                        end_time=datetime.now(timezone.utc) + timedelta(days=7),
                        start_date=datetime.now(timezone.utc),
                        end_date=datetime.now(timezone.utc) + timedelta(days=7)
                    ),
                availabilities=[Availability(
                    day=day_list[i],
                    shift_availability=[True, False, True]
                )]
            ).model_dump())


        employee_data = {
            "id": id,
            "employee_id": id,
            "name": name,
            "contact": contact,
            "phone": phone,
            "role": role,
            "employer_id": employer_id,
            "weekly_availability": weekly_availability
        }
        success = await FirestoreBaseTool._create_firestore("Employees", employee_data)
        return {"success": success}

    async def _arun(
        self, id: str, name: str, contact: str, phone: str, role: str, employer_id: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(id, name, contact, phone, role, employer_id, run_manager)

class EmployersReadTool(BaseTool):
    """Tool to read data from the Employers collection in Firestore."""

    name: str = "EmployersReadTool"
    description: str = (
        "A tool to query the Employers collection in Google Firestore. "
        "Use this tool to retrieve employer documents based on specific fields."
    )
    args_schema: Type[BaseModel] = EmployersReadInput
    return_direct: bool = False

    async def _run(
        self, field: str, value: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        return await FirestoreBaseTool._query_firestore("Employers", field, value)

    async def _arun(
        self, field: str, value: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(field, value, run_manager)

class EmployersWriteTool(BaseTool):
    """Tool to create new employer documents in Firestore."""

    name: str = "EmployersWriteTool"
    description: str = (
        "A tool to create new documents in the Employers collection in Google Firestore. "
        "Use this tool to add new employers by providing complete employer data."
    )
    args_schema: Type[BaseModel] = EmployerCreationInput
    return_direct: bool = False

    async def _run(
        self, employer_id: str, id: str, name: str, contact: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        employer_data = {
            "employer_id": employer_id,
            "id": id,
            "name": name,
            "contact": contact
        }
        success = await FirestoreBaseTool._create_firestore("Employers", employer_data)
        return {"success": success}

    async def _arun(
        self, employer_id: str, id: str, name: str, contact: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(employer_id, id, name, contact, run_manager)

class SchedulesReadTool(BaseTool):
    """Tool to read data from the Schedules collection in Firestore."""

    name: str = "SchedulesReadTool"
    description: str = (
        "A tool to query the Schedules collection in Google Firestore. "
        "Use this tool to retrieve schedule documents based on specific fields."
    )
    args_schema: Type[BaseModel] = SchedulesReadInput
    return_direct: bool = False

    async def _run(
        self, field: str, value: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        return await FirestoreBaseTool._query_firestore("Schedules", field, value)

    async def _arun(
        self, field: str, value: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(field, value, run_manager)
class SchedulesWriteTool(BaseTool):
    """Tool to create new schedule documents in Firestore."""

    name: str = "SchedulesWriteTool"
    description: str = (
        "A tool to create new documents in the Schedules collection in Google Firestore. "
        "Use this tool to add new schedules by providing complete schedule data."
    )
    args_schema: Type[BaseModel] = ScheduleCreationInput
    return_direct: bool = False

    async def _run(
        self, schedule_id: str, id: str, employee_id: str, employer_id: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        schedule_data = {
            "schedule_id": schedule_id,
            "id": id,
            "employee_id": employee_id,
            "employer_id": employer_id
        }
        success = await FirestoreBaseTool._create_firestore("Schedules", schedule_data)
        return {"success": success}

    async def _arun(
        self, schedule_id: str, id: str, employee_id: str, employer_id: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(schedule_id, id, employee_id, employer_id, run_manager)
class AssignedSchedulesReadTool(BaseTool):
    """Tool to read data from the AssignedSchedules collection in Firestore."""

    name: str = "AssignedSchedulesReadTool"
    description: str = (
        "A tool to query the AssignedSchedules collection in Google Firestore. "
        "Use this tool to retrieve predicted schedule documents based on specific fields."
    )
    args_schema: Type[BaseModel] = AssignedSchedulesReadInput
    return_direct: bool = False

    async def _run(
        self, field: str, value: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        return await FirestoreBaseTool._query_firestore("AssignedSchedules", field, value)

    async def _arun(
        self, field: str, value: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(field, value, run_manager)

class ModelBuilderToolInput(BaseModel):
    operation: str = Field(description="The operation to perform: 'create', 'update', 'delete' or 'read'.")
    data_type: str = Field(description="The type of data to perform the operation on, e.g., 'Employee'.")
    data: Dict[str, Any] = Field(description="Partial data for the model.", default={})
    

class EmployeesDeleteTool(BaseTool):
    name: str = "employees_delete_tool"
    description: str = "Delete an employee from the database"
    args_schema: Type[BaseModel] = EmployeesDeleteInput

    def _run(self, name: str) -> str:
        api = FirestoreAPI()
        try:
            api.delete_employee(name)
            return f"Employee with name {name} has been deleted."
        except Exception as e:
            return f"Error deleting employee: {str(e)}"

    async def _arun(self, name: str) -> str:
        return self._run(name)

class EmployersDeleteTool(BaseTool):
    name: str = "employers_delete_tool"
    description: str = "Delete an employer from the database"
    args_schema: Type[BaseModel] = EmployerDeleteInput

    def _run(self, name: str) -> str:
        api = FirestoreAPI()
        try:
            api.delete_employer(name)
            return f"Employer with name {name} has been deleted."
        except Exception as e:
            return f"Error deleting employer: {str(e)}"

    async def _arun(self, name: str) -> str:
        return self._run(name)

class SchedulesDeleteTool(BaseTool):
    name: str = "schedules_delete_tool"
    description: str = "Delete a schedule from the database"
    args_schema: Type[BaseModel] = ScheduleDeleteInput

    def _run(self, name: str) -> str:
        api = FirestoreAPI()
        try:
            api.delete_schedule(name)
            return f"Schedule with name {name} has been deleted."
        except Exception as e:
            return f"Error deleting schedule: {str(e)}"

    async def _arun(self, name: str) -> str:
        return self._run(name)

class AssignedSchedulesDeleteTool(BaseTool):
    name: str = "assigned_schedules_delete_tool"
    description: str = "Delete an assigned schedule from the database"
    args_schema: Type[BaseModel] = AssignedScheduleDeleteInput

    def _run(self, name: str) -> str:
        api = FirestoreAPI()
        try:
            api.delete_assigned_schedule(name)
            return f"Assigned schedule with name {name} has been deleted."
        except Exception as e:
            return f"Error deleting assigned schedule: {str(e)}"

    async def _arun(self, name: str) -> str:
        return self._run(name)


class CSVXLSXProcessInput(BaseModel):
    name: str = "Name of the file"
    file_path: str = "Path to the CSV or XLSX file"

class CSVXLSXProcessTool(BaseTool):
    name: str = "csv_xlsx_process_tool"
    description: str = "Process a CSV or XLSX file to understand its contents, particularly for employee data"
    args_schema: Type[BaseModel] = CSVXLSXProcessInput

    def _run(self, file_path: str) -> Dict[str, Any]:
        try:
            # Determine file type and read accordingly
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith('.xlsx'):
                df = pd.read_excel(file_path)
            else:
                raise ValueError("Unsupported file format. Please provide a CSV or XLSX file.")

            # Process the header
            headers = df.columns.tolist()

            # Try to understand the content
            sample_data = df.head(5).to_dict('records')
            
            # Check if the data matches the Employee model
            employee_fields = set(Employee.__fields__.keys())
            matching_fields = set(headers) & employee_fields
            
            is_employee_data = len(matching_fields) / len(employee_fields) > 0.5  # If more than 50% fields match

            # Upload the data to the database
            for index, row in df.iterrows():


                # randomly generate the weekly availabilities   
                weekly_availability = []

                day_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
                for i in range(7):
                    weekly_availability.append(WeeklyAvailability(
                        time_range=TimeRange(
                            start_time=datetime.now(timezone.utc),
                            end_time=datetime.now(timezone.utc) + timedelta(days=7),
                            start_date=datetime.now(timezone.utc),
                            end_date=datetime.now(timezone.utc) + timedelta(days=7)
                        ),
                        availabilities=[Availability(
                            day=day_list[i],
                            shift_availability=[True, False, True]
                        )]
                    ).model_dump()) 


                employee_data = {
                    "id": row.get("id"),
                    "employee_id": row.get("id"),
                    "name": row.get("name"),
                    "contact": row.get("contact"),
                    "phone": row.get("phone"),
                    "role": row.get("role"),
                    "employer_id": row.get("employer_id"),
                    "availability": weekly_availability
                }
                FirestoreBaseTool._create_firestore("Employees", employee_data)

            return {
                "headers": headers,
                "sample_data": sample_data,
                "total_rows": len(df),
                "is_likely_employee_data": is_employee_data,
                "matching_employee_fields": list(matching_fields) if is_employee_data else []
            }

        except Exception as e:
            return f"Error processing file: {str(e)}"

    async def _arun(self, file_path: str) -> Dict[str, Any]:
        return self._run(file_path)



import base64
# from PIL import Image
# from io import BytesIO

class ImageProcessInput(BaseModel):
    file_path: str = Field(..., description="Path to the image file")
class ImageProcessTool(BaseTool):
    name: str = "image_process_tool"
    description: str = "Process and analyze an image for use in the scheduling system, such as employees or employers etc"
    args_schema: Type[BaseModel] = ImageProcessInput

    def _run(self, file_path: str) -> Dict[str, Any]:
        try:
            # Read the image file
            with open(file_path, "rb") as image_file:
                image_data = base64.b64encode(image_file.read()).decode("utf-8")

            # Prepare the message for the LLM
            message = HumanMessage(
                content=[
                    {"type": "text", "text": "Analyze the image and return the data in a structured format"},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{image_data}"},
                    },
                ]
            )

            # Invoke the LLM
            ai_msg = llm.invoke([message])

            return {"analysis": ai_msg.content}

        except Exception as e:
            return {"error": f"Error processing image: {str(e)}"}

    async def _arun(self, file_path: str) -> Dict[str, Any]:
        return self._run(file_path)
