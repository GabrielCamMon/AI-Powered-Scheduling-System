# chainlit_app.py

import chainlit as cl
from chainlit.types import ThreadDict
from agent import setup_agent
from models.schema import OnboardingData, EmployeeDetails
from parsers import parsers
from pydantic import ValidationError
from langchain_core.messages.human import HumanMessage
import chainlit.data as cl_data
from cl_data_persistence import SQLiteDataLayer
import uuid
import asyncio
# Initialize the agent
graph = setup_agent()


thread_id = str(uuid.uuid4())

config = {
    "thread_id": thread_id,
}


@cl.on_chat_start
async def on_chat_start():
    await cl.Message(content="Welcome to the Employee Scheduling System setup! Let's get started. Please provide the business hours, staff requirement, and the first employee's details.").send()
    cl.user_session.set("state", {"messages": [], "onboarding_data": OnboardingData().dict()})
    cl.user_session.set("awaiting_confirmation", False)

@cl.on_message
async def main(message: cl.Message):
    state = cl.user_session.get("state")
    onboarding_data = OnboardingData(**state.get("onboarding_data", {}))
    previous_onboarding_data = onboarding_data.model_copy(deep=True)
    user_input = message.content

    # Append user's message to messages in state
    messages = state.get('messages', [])
    messages.append({'role': 'user', 'content': user_input})
    state['messages'] = messages

    parsing_successful = False

    # Define an async function to run parser.invoke in a thread
    async def parse_with_parser(parser_name, user_input):
        try:
            # Run the blocking invoke method in a separate thread
            result = await asyncio.to_thread(parsers[parser_name].invoke, {"query": user_input})
            if result and any(result.dict().values()):
                return (parser_name, result)
        except ValidationError:
            pass
        return (parser_name, None)

    # Create parsing tasks for all parsers
    parsing_tasks = [
        parse_with_parser("business_hours", user_input),
        parse_with_parser("staff_requirement", user_input),
        parse_with_parser("employee_details", user_input),
    ]

    # Run all parsing tasks concurrently
    parsing_results = await asyncio.gather(*parsing_tasks, return_exceptions=True)
    parsing_successful = False

    # Process parsing results
    for parser_name, result in parsing_results:
        if result not in (None, Exception()):
            parsing_successful = True
            if parser_name == "business_hours":
                for field, value in result.dict().items():
                    if value:
                        setattr(onboarding_data.business_hours, field, value)
            elif parser_name == "staff_requirement":
                if result.staff_per_shift is not None:
                    onboarding_data.staff_requirement.staff_per_shift = result.staff_per_shift
            elif parser_name == "employee_details":
                employee = EmployeeDetails(**result.dict())
                onboarding_data.employees.append(employee)

    # Update the state with new onboarding data
    state["previous_onboarding_data"] = previous_onboarding_data.dict()
    state["onboarding_data"] = onboarding_data.dict()
    cl.user_session.set("state", state)

    # Invoke the graph
    result = await graph.ainvoke(state, config)

    # Update state with result
    messages = result.get('messages', [])
    state['messages'] = messages
    onboarding_data = OnboardingData(**result.get('onboarding_data', {}))
    state['onboarding_data'] = onboarding_data.dict()
    cl.user_session.set('state', state)

    # Find the last assistant message
    assistant_messages = [msg for msg in messages if not isinstance(msg, HumanMessage)]
    if assistant_messages:
        assistant_message = assistant_messages[-1].content # AIMessage
        await cl.Message(content=assistant_message).send()

    # Check if onboarding is complete
    if result.get('onboarding_complete'):
        await cl.Message(content="Thank you! Your onboarding is complete.").send()
        # Proceed to save data or next steps

        # TODO: send to db or something
    else:
        # Continue the conversation
        pass

@cl.on_chat_end
async def on_chat_end():
    print("The user disconnected!")

@cl.on_stop
async def on_stop():
    print("The user wants to stop the task!")



# Initialize the custom data layer
cl_data._data_layer = SQLiteDataLayer()
