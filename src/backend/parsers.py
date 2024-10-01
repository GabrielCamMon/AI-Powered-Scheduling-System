# parsers.py

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from typing import Dict

# Define Pydantic models for each type of input

class BusinessHours(BaseModel):
    days: str = Field(description="Days of operation, e.g., Mon-Sun")
    opening_time: str = Field(description="Opening time in HH:MM format, e.g., 11:00")
    closing_time: str = Field(description="Closing time in HH:MM format, e.g., 22:00")

class StaffRequirement(BaseModel):
    staff_per_shift: int = Field(description="Number of staff required per shift")

class EmployeeDetails(BaseModel):
    name: str = Field(description="Full name of the employee")
    role: str = Field(description="Role or position of the employee")
    availability: str = Field(description="Availability status (e.g., Available, Maybe, Not Available)")

# Initialize the LLM (Gemini)
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest")

# Function to create a parser with a given prompt and model
def create_parser(model, template: str, pydantic_model: BaseModel):
    parser = JsonOutputParser(pydantic_object=pydantic_model)
    prompt = PromptTemplate(
        template=template,
        input_variables=["query"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    chain = prompt | model | parser
    return chain

# Define parsers for each onboarding step

# 1. Business Hours Parser
business_hours_template = (
    "Extract the business operating days and hours from the user input.\n"
    "{format_instructions}\n"
    "User Input: {query}\n"
)

business_hours_parser = create_parser(
    model=llm,
    template=business_hours_template,
    pydantic_model=BusinessHours
)

# 2. Staff Requirement Parser
staff_requirement_template = (
    "Extract the number of staff required per shift from the user input.\n"
    "{format_instructions}\n"
    "User Input: {query}\n"
)

staff_requirement_parser = create_parser(
    model=llm,
    template=staff_requirement_template,
    pydantic_model=StaffRequirement
)

# 3. Employee Details Parser
employee_details_template = (
    "Extract the employee's name, role, and availability from the user input.\n"
    "{format_instructions}\n"
    "User Input: {query}\n"
)

employee_details_parser = create_parser(
    model=llm,
    template=employee_details_template,
    pydantic_model=EmployeeDetails
)

# Export parsers for use in other modules
parsers = {
    "business_hours": business_hours_parser,
    "staff_requirement": staff_requirement_parser,
    "employee_details": employee_details_parser,
}
