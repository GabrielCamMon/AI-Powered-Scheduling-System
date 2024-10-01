# agent.py

from langgraph.graph.message import AnyMessage, add_messages
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition
from langgraph.checkpoint.memory import MemorySaver
from typing_extensions import TypedDict
from typing import Annotated
from pydantic import BaseModel
from datetime import datetime
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable, RunnableConfig

from langchain_core.messages import ToolMessage
from langchain_core.runnables import RunnableLambda
from langgraph.prebuilt import ToolNode
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from parsers import parsers  # Import the parsers

# GOOGLE_API_KEY = os.environ["GOOGLE_API_KEY"]
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest")

def handle_tool_error(state) -> dict:
    error = state.get("error")
    tool_calls = state["messages"][-1].tool_calls
    return {
        "messages": [
            ToolMessage(
                content=f"Error: {repr(error)}\n please fix your mistakes.",
                tool_call_id=tc["id"],
            )
            for tc in tool_calls
        ]
    }

def create_tool_node_with_fallback(tools: list) -> dict:
    return ToolNode(tools).with_fallbacks(
        [RunnableLambda(handle_tool_error)], exception_key="error"
    )



class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    employer_info: dict

class Assistant:
    def __init__(self, runnable: Runnable):
        self.runnable = runnable

    def __call__(self, state: State, config: RunnableConfig):
        # Implement assistant logic here
        result = self.runnable.invoke(state)
        return {"messages": result}

def setup_agent():
    # Initialize the assistant prompt using Gemini via parsers
    primary_assistant_prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistant guiding the user through the onboarding process for setting up an employee scheduling system. "
                "Ask relevant questions to gather necessary information."
            ),
            ("placeholder", "{messages}"),
        ]
    ).partial(time=datetime.now())

    # Define tools if any (for this example, we'll keep it simple)
    part_1_tools = []  # Add tools if necessary

    # Create the runnable assistant
    part_1_assistant_runnable = primary_assistant_prompt | llm |parsers["business_hours"]

    # Initialize the assistant
    assistant = Assistant(part_1_assistant_runnable)

    # Build the graph
    builder = StateGraph(State)
    builder.add_node("assistant", assistant)
    # Add tools node if tools are defined
    if part_1_tools:
        builder.add_node("tools", create_tool_node_with_fallback(part_1_tools))
        builder.add_edge("assistant", "tools")
        builder.add_conditional_edges("assistant", tools_condition)
    builder.add_edge(START, "assistant")

    # Setup memory
    memory = MemorySaver()
    graph = builder.compile(checkpointer=memory)

    return graph
