# agent.py

from langgraph.graph.message import AnyMessage, add_messages
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from typing_extensions import TypedDict
from typing import Annotated
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages.ai import AIMessage
from langchain_core.runnables import Runnable, RunnableConfig
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI

from models.schema import OnboardingData
from parsers import parsers


SYS_PROMPT = """
Assist the user in defining their employee schedule in the employee scheduling system SCRAM.

Be helpful, but keep the user focused on the task.

The data we need includes:

- `BusinessHours`:
  - `days`: Days of operation, e.g., Mon-Sun
  - `opening_time`: Opening time in HH:MM format, e.g., 11:00
  - `closing_time`: Closing time in HH:MM format, e.g., 22:00
- `StaffRequirement`:
  - `staff_per_shift`: Number of staff required per shift
- `EmployeeDetails`:
  - `name`: Full name of the employee
  - `role`: Role or position of the employee
  - `availability`: Availability status (e.g., Available, Maybe, Not Available)

# Steps

1. **Provide Business Hours Information**:
    - Enter the days of operation.
    - Provide the opening and closing times.
2. **Specify Staff Requirements**:
    - Enter the number of staff required per shift.
3. **Enter Employee Details**:
    - For each employee, provide their name, role, and availability status.

# Output Format

Ensure the output conforms to the following JSON structure:

```json
{
  "business_hours": {
    "days": "[days of operation]",
    "opening_time": "[HH:MM]",
    "closing_time": "[HH:MM]"
  },
  "staff_requirement": {
    "staff_per_shift": [number of staff]
  },
  "employees": [
    {
      "name": "[employee name]",
      "role": "[employee role]",
      "availability": "[availability status]"
    },
    ...
  ]
}
```

# Examples

Example 1:
```json
{
  "business_hours": {
    "days": "Mon-Fri",
    "opening_time": "09:00",
    "closing_time": "17:00"
  },
  "staff_requirement": {
    "staff_per_shift": 5
  },
  "employees": [
    {
      "name": "Alice Johnson",
      "role": "Manager",
      "availability": "Available"
    },
    {
      "name": "Bob Smith",
      "role": "Cashier",
      "availability": "Maybe"
    }
  ]
}
```

Example 2:
```json
{
  "business_hours": {
    "days": "Sat-Sun",
    "opening_time": "10:00",
    "closing_time": "14:00"
  },
  "staff_requirement": {
    "staff_per_shift": 3
  },
  "employees": [
    {
      "name": "Charlie Brown",
      "role": "Barista",
      "availability": "Not Available"
    }
  ]
}
```

# Notes

Ensure all required fields are filled out accurately. If any required fields are missing, please provide the missing data before finalizing the schedule."""

class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    onboarding_data: OnboardingData
    previous_onboarding_data: OnboardingData
# agent.py

class Assistant:
    def __init__(self, parsers):
        self.parsers = parsers
class Assistant:
    def __init__(self, parsers):
        self.parsers = parsers
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro")
        self.fast_llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest")

    async def __call__(self, state: State, config: RunnableConfig):
        onboarding_data = OnboardingData(**state.get("onboarding_data", {}))
        messages = state.get("messages", [])
        user_message = messages[-1].content if messages else ''
        missing_fields = onboarding_data.get_missing_fields()

        # Use LLM to determine user's intent
        intent = await self.detect_intent(user_message)


        # Check if any new data was provided by comparing previous and current onboarding data
        previous_onboarding_data = OnboardingData(**state.get("previous_onboarding_data", {}))
        data_changed = onboarding_data != previous_onboarding_data

        # TODO: do some nice conversational stuff in case the user just fucks around, using the SYS_PROMPT (courtesy of OpenAI's new prompt generator)
        # if not data_changed:
        #     # No new information was provided
        #     # Decide how to respond based on the intent or conversation context
        #     if intent == 'affirmative':
        #         # User agrees but no new data provided
        #         if missing_fields:
        #             next_field = missing_fields[0]
        #             prompt = await self.generate_prompt_for_missing_field(next_field, onboarding_data)
        #             messages.append({'role': 'assistant', 'content': prompt})
        #         else:
        #             confirmation_message = "We've already collected all the necessary information. Would you like to review the summary or make any changes?"
        #             messages.append({'role': 'assistant', 'content': confirmation_message})

        #         return {'messages': messages, 'onboarding_data': onboarding_data.dict()}
        #     else:
        #         # Provide a default response
        #         prompt = await self.llm.ainvoke([{"role": "system", "content": SYS_PROMPT}, *messages[-3:], {'role': 'user', 'content': user_message}])
        #         messages.append({'role': 'assistant', 'content': prompt.content})

        #         return {'messages': messages, 'onboarding_data': onboarding_data.dict()}

        if intent == 'stop_adding_employees' or intent == 'negative':
            # User wants to stop adding employees
            if missing_fields:
                # Check if there are still missing fields other than employees
                remaining_fields = [field for field in missing_fields if not field.startswith('employees')]
                if remaining_fields:
                    next_field = remaining_fields[0]
                    prompt = await self.generate_prompt_for_missing_field(next_field, onboarding_data)
                    messages.append({'role': 'assistant', 'content': prompt})
                    return {'messages': messages, 'onboarding_data': onboarding_data.dict()}
                else:
                    # All required data collected
                    confirmation_message = "Great! We've collected all the necessary information. Here's a summary:\n"
                    summary = self.generate_summary(onboarding_data)
                    full_message = confirmation_message + summary
                    messages.append({'role': 'assistant', 'content': full_message})
                    return {'messages': messages, 'onboarding_data': onboarding_data.dict()}
            else:
                # No missing fields
                confirmation_message = "Great! We've collected all the necessary information. Here's a summary:\n"
                summary = self.generate_summary(onboarding_data)
                full_message = confirmation_message + summary
                messages.append({'role': 'assistant', 'content': full_message})
                return {'messages': messages, 'onboarding_data': onboarding_data.dict()}

        elif intent == 'request_summary':
            # User wants a summary
            summary = self.generate_summary(onboarding_data)
            messages.append({'role': 'assistant', 'content': summary})
            return {'messages': messages, 'onboarding_data': onboarding_data.dict()}

        elif intent == 'confirm':
            # User wants to finalize onboarding
            messages.append({'role': 'assistant', 'content': "Thank you! Your onboarding is complete."})
            return {'messages': messages, 'onboarding_data': onboarding_data.dict(), 'onboarding_complete': True}

        elif intent == 'change_data':
            # User wants to change data
            messages.append({'role': 'assistant', 'content': "Sure, please specify the information you'd like to change."})
            return {'messages': messages, 'onboarding_data': onboarding_data.dict()}

        elif intent == 'affirmative':
            # User wants to add another employee
            prompt = "Please provide the next employee's name, role, and availability."
            messages.append({'role': 'assistant', 'content': prompt})
            return {'messages': messages, 'onboarding_data': onboarding_data.dict()}

        else:
            # Default behavior: proceed to collect missing fields
            if missing_fields:
                next_field = missing_fields[0]
                prompt = await self.generate_prompt_for_missing_field(next_field, onboarding_data)
                messages.append({'role': 'assistant', 'content': prompt})
                return {'messages': messages, 'onboarding_data': onboarding_data.dict()}
            else:
                # All required data collected
                confirmation_message = "Great! We've collected all the necessary information. Here's a summary:\n"
                summary = self.generate_summary(onboarding_data)
                full_message = confirmation_message + summary
                messages.append({'role': 'assistant', 'content': full_message})
                return {'messages': messages, 'onboarding_data': onboarding_data.dict()}

    async def detect_intent(self, user_message: str) -> str:
        # Use LLM to classify the user's intent
        prompt = f"""
You are an AI assistant that classifies user messages into intents. Possible intents are:

- add_employee
- stop_adding_employees
- request_summary
- confirm
- change_data
- provide_information
- affirmative
- negative

Given the user's message: "{user_message}", classify it into one of these intents.

Respond with the intent only.
"""
        response: AIMessage = await self.fast_llm.ainvoke([{'role': 'user', 'content': prompt}]) # AIMessage
        intent = response.content.strip().lower()
        # Ensure the intent is one of the expected intents
        valid_intents = ['add_employee', 'stop_adding_employees', 'request_summary', 'confirm', 'change_data', 'provide_information', 'affirmative', 'negative']
        if intent in valid_intents:
            return intent
        else:
            return 'provide_information'  # Default intent

    # Rest of the Assistant class remains the same

    async def generate_prompt_for_missing_field(self, field_name: str, onboarding_data: OnboardingData):
        # Map field names to user-friendly prompts
        field_prompts = {
            "business_hours.days": "Could you tell me the days your business operates? For example, Monday to Friday.",
            "business_hours.opening_time": "What time does your business typically open? Please provide the opening time, such as 09:00.",
            "business_hours.closing_time": "And what time does your business close each day?",
            "staff_requirement.staff_per_shift": "How many staff members do you need per shift to run your business smoothly?",
            "employees": "Let's add your first employee. Please provide their name, role, and availability (e.g., 'John Doe, Manager, Full-Time').",
            # For employee sub-fields, we can prompt accordingly
            "employees[0].name": "What's the name of the employee?",
            "employees[0].role": "What is their role or position?",
            "employees[0].availability": "When is the employee available to work?",
        }

        # Provide context by mentioning what has been collected so far
        context = ""
        if field_name.startswith("employees") and onboarding_data.employees:
            last_employee = onboarding_data.employees[-1]
            if not last_employee.name:
                field_prompts[field_name] = "What's the name of the employee?"
            elif not last_employee.role:
                field_prompts[field_name] = f"What is {last_employee.name}'s role or position?"
            elif not last_employee.availability:
                field_prompts[field_name] = f"When is {last_employee.name} available to work?"
        elif field_name == "employees":
            context = "So far, we've collected your business hours and staff requirements."

        prompt = field_prompts.get(field_name, "Please provide the required information.")
        if context:
            prompt = context + "\n" + prompt
        return prompt

    def generate_summary(self, onboarding_data: OnboardingData):
        # Generate a readable summary of the collected data
        summary = ""
        bh = onboarding_data.business_hours
        summary += f"Business Hours:\n- Days: {bh.days}\n- Opening Time: {bh.opening_time}\n- Closing Time: {bh.closing_time}\n"
        sr = onboarding_data.staff_requirement
        summary += f"\nStaff Requirement:\n- Staff per Shift: {sr.staff_per_shift}\n"
        if onboarding_data.employees:
            summary += "Employees:\n"
            for idx, emp in enumerate(onboarding_data.employees):
                summary += f"  Employee {idx + 1}:\n"
                summary += f"    - Name: {emp.name}\n"
                summary += f"    - Role: {emp.role}\n"
                summary += f"    - Availability: {emp.availability}\n"
        else:
            summary += "No employees added yet.\n"
        return summary


def setup_agent():
    # Build the graph
    builder = StateGraph(State)
    assistant = Assistant(parsers)
    builder.add_node("assistant", assistant)
    builder.add_edge(START, "assistant")
    builder.add_edge("assistant", END)

    # Setup memory
    memory = MemorySaver()
    graph = builder.compile(checkpointer=memory)
    return graph
