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


from datetime import timezone
cred = credentials.Certificate(Path(__file__).parent / 'db' / 'scheduling-sys-db-firebase.json')
try:
    firebase_admin.initialize_app(cred)
except ValueError:
    # App already initialized, retrieve the existing app
    firebase_admin.get_app()
db = firestore.client()


# Initialize the language model
llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", )



from datetime import datetime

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
            doc_ref = db.collection(collection).document()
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
    # weekly_availability: List[Dict[str, Any]] = Field(
    #     description="Weekly availability details of the employee."
    # )
    phone: str = Field(description="Phone number of the employee.")
    role: str = Field(description="Role of the employee within the organization.")

class EmployeesReadInput(BaseModel):
    field: str = Field(description="Field to query in the Employees collection.")
    value: str = Field(description="Value to match in the specified field.")

class EmployersReadInput(BaseModel):
    field: str = Field(description="Field to query in the Employers collection.")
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
    field: str = Field(description="Field to query in the Schedules collection.")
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
        self, id: str, name: str, contact: str, phone: str, role: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        employee_data = {
            "id": id,
            "name": name,
            "contact": contact,
            "phone": phone,
            "role": role
        }
        success = await FirestoreBaseTool._create_firestore("Employees", employee_data)
        return {"success": success}

    async def _arun(
        self, id: str, name: str, contact: str, phone: str, role: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(id, name, contact, phone, role, run_manager)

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


class ModelBuilderTool(BaseTool):
    """Tool to structure user input and create events for creating, updating, deleting, or reading models."""

    name: str = "ModelBuilderTool"
    description: str = (
        "A tool to structure user input for creating, updating, deleting, or reading entries in the database. "
        "It builds the model data ensuring all required fields are provided and valid."
    )
    args_schema: Type[BaseModel] = ModelBuilderToolInput
    return_direct: bool = False

    async def _run(
        self, operation: str, data_type: str, data: Dict[str, Any], run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> Any:
        operation = operation.lower()
        data_type = data_type

        if operation not in ["create", "update", "delete", "read"]:
            raise ToolException("ModelBuilderTool only supports 'create', 'update', 'delete', and 'read' operations.")

        if not data_type:
            raise ToolException("'data_type' must be provided for all operations.")

        # Dynamically get the model class based on data_type
        try:
            model_class = globals()[data_type]
        except KeyError:
            raise ToolException(f"Model '{data_type}' does not exist.")

        event = {
            "type": operation,
            "data_type": data_type,
        }

        if operation in ["create", "update"]:
            if not parsed_input.data:
                raise ToolException("'data' must be provided for create and update operations.")
            # Validate and construct the model
            try:
                model_instance = model_class(**parsed_input.data)
                event["data"] = model_instance.dict()
            except Exception as e:
                raise ToolException(f"Data validation failed: {e}")
        elif operation == "delete":
            if not parsed_input.data or "id" not in parsed_input.data:
                raise ToolException("'id' must be provided in 'data' for delete operation.")
            event["id"] = parsed_input.data["id"]
        elif operation == "read":
            if parsed_input.data:
                event["filter"] = parsed_input.data
            else:
                event["filter"] = {}

        return event

    async def _arun(
        self, operation: str, data_type: str, data: Dict[str, Any], run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> Any:
        return await self._run(operation, data_type, data, run_manager)
    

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
