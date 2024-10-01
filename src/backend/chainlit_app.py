# chainlit_app.py

import chainlit as cl
from chainlit.types import ThreadDict
from models.schema import EmployeeScheduleSchema
from agent import setup_agent
from utils import (
    parse_business_hours,
    parse_staff_requirement,
    parse_employee_details,
    create_default_schedule
)
from pydantic import ValidationError

# Initialize the agent
graph = setup_agent()

@cl.on_chat_start
async def on_chat_start():
    cl.user_session.set("state", {"messages": [], "employer_info": {}})
    cl.user_session.set("stage", "ask_business_hours")
    await cl.Message("Welcome to the Employee Scheduling System setup! Let's get started.").send()

@cl.on_message
async def main(message: cl.Message):
    state = cl.user_session.get("state")
    stage = cl.user_session.get("stage")
    
    if stage == "ask_business_hours":
        try:
            business_info = parse_business_hours(message.content)
            state["employer_info"].update(business_info)
            cl.user_session.set("state", state)
            cl.user_session.set("stage", "ask_staff_requirement")
            await cl.Message(
                f"OK, your business is open {business_info['days']} from {business_info['opening_time']} to {business_info['closing_time']}. "
                "How many staff do you need per shift?"
            ).send()
        except ValidationError:
            await cl.Message(
                "I couldn't understand your business hours. Please provide them in the format: 'My business is open [Days] between [Opening Time]-[Closing Time]'."
            ).send()
    
    elif stage == "ask_staff_requirement":
        try:
            staff_info = parse_staff_requirement(message.content)
            staff_required = staff_info["staff_per_shift"]
            state["employer_info"]["staff_per_shift"] = staff_required
            cl.user_session.set("state", state)
            cl.user_session.set("stage", "confirm_setup")
            # Create default schedule
            schedule = create_default_schedule(staff_required)
            state["schedule"] = schedule.dict()
            cl.user_session.set("state", state)
            await cl.Message(
                f"Perfect. I have set up {staff_required} staff for each shift. Let's add your first employee."
            ).send()
            cl.user_session.set("stage", "add_employee")
            await cl.Message(
                "Please provide the details of your first employee (e.g., 'John Doe, Manager, Available')."
            ).send()
        except ValidationError:
            await cl.Message(
                "I couldn't understand the number of staff required. Please enter a valid number."
            ).send()
    
    elif stage == "add_employee":
        try:
            employee_info = parse_employee_details(message.content)
            employee = employee_info
            if "employees" not in state["employer_info"]:
                state["employer_info"]["employees"] = []
            state["employer_info"]["employees"].append(employee)
            cl.user_session.set("state", state)
            await cl.Message(f"Added employee: {employee['name']}, Role: {employee['role']}, Availability: {employee['availability']}.").send()
            cl.user_session.set("stage", "ask_add_another_employee")
            await cl.Message(
                "Would you like to add another employee? (yes/no)"
            ).send()
        except ValidationError:
            await cl.Message(
                "I couldn't understand the employee details. Please provide them in the format: 'Name, Role, Availability'."
            ).send()
    
    elif stage == "ask_add_another_employee":
        response = message.content.strip().lower()
        if response in ["yes", "y"]:
            cl.user_session.set("stage", "add_employee")
            await cl.Message(
                "Please provide the details of the next employee (e.g., 'Jane Smith, Chef, Maybe')."
            ).send()
        elif response in ["no", "n"]:
            cl.user_session.set("stage", "completed")
            # Here you can process the collected data or save it to a database
            await cl.Message("Great! Your employee scheduling system has been set up successfully.").send()
            await cl.Message("Here's a summary of your setup:").send() 
            try:
                schedule = EmployeeScheduleSchema(**state["schedule"])
                await cl.Message(schedule.json(indent=2)).send()
                await cl.Message(f"Employees:\n" + "\n".join([f"- {e['name']}, {e['role']}, {e['availability']}" for e in state["employer_info"]["employees"]])).send()
            except ValidationError:
                await cl.Message("There was an error in setting up the schedule.").send()
        else:
            await cl.Message("Please respond with 'yes' or 'no'. Would you like to add another employee?").send()
    
    elif stage == "completed":
        await cl.Message("Your onboarding is already completed. If you need to make changes, please restart the setup.").send()
    
    else:
        await cl.Message("I'm not sure how to help with that. Please follow the onboarding steps.").send()

@cl.on_chat_end
def on_chat_end():
    print("The user disconnected!")

@cl.on_stop
def on_stop():
    print("The user wants to stop the task!")
