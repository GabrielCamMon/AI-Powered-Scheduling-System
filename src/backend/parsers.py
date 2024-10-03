# parsers.py

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from typing import Dict, Optional

from models.schema import BusinessHours, StaffRequirement, EmployeeDetails
# Define Pydantic models for each type of input
# class BusinessHours(BaseModel):
#     days: Optional[str] = Field(None, description="Days of operation, e.g., Mon-Sun")
#     opening_time: Optional[str] = Field(None, description="Opening time in HH:MM format, e.g., 11:00")
#     closing_time: Optional[str] = Field(None, description="Closing time in HH:MM format, e.g., 22:00")

# class StaffRequirement(BaseModel):
#     staff_per_shift: Optional[int] = Field(None, description="Number of staff required per shift")

# class EmployeeDetails(BaseModel):
#     name: Optional[str] = Field(None, description="Full name of the employee")
#     role: Optional[str] = Field(None, description="Role or position of the employee")
#     availability: Optional[str] = Field(None, description="Availability status (e.g., Available, Maybe, Not Available)")

# Initialize the LLM (Gemini)
llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro")

def create_parser(model, template: str, pydantic_model: BaseModel):
    parser = PydanticOutputParser(pydantic_object=pydantic_model)
    prompt = PromptTemplate(
        template=template,
        input_variables=["query"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    chain = prompt | model | parser
    return chain

# Define parsers for each onboarding step
business_hours_template = (
    "Extract any business operating days and hours from the user input. If any information is missing, leave that field empty.\n"
    "{format_instructions}\n"
    "User Input: {query}\n"
)

business_hours_parser = create_parser(
    model=llm,
    template=business_hours_template,
    pydantic_model=BusinessHours
)

staff_requirement_template = (
    "Extract the number of staff required per shift from the user input. If the information is missing, leave it empty.\n"
    "{format_instructions}\n"
    "User Input: {query}\n"
)

staff_requirement_parser = create_parser(
    model=llm,
    template=staff_requirement_template,
    pydantic_model=StaffRequirement
)

employee_details_template = (
    "Extract any employee details from the user input, including name, role, and availability. If any information is missing, leave that field empty.\n"
    "{format_instructions}\n"
    "User Input: {query}\n"
)

employee_details_parser = create_parser(
    model=llm,
    template=employee_details_template,
    pydantic_model=EmployeeDetails
)

parsers = {
    "business_hours": business_hours_parser,
    "staff_requirement": staff_requirement_parser,
    "employee_details": employee_details_parser,
}
