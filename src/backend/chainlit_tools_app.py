import chainlit as cl
from tool_agent import agent_executor
import logging
from langchain_core.messages import AIMessage, HumanMessage


from pydantic import BaseModel, Field
from typing import Optional

class FileModel(BaseModel):
    name: str = Field(..., description="Name of the file")
    id: str = Field(..., description="Unique identifier for the file")
    chainlit_key: str = Field(..., description="Chainlit-specific key for the file")
    url: Optional[str] = Field(None, description="URL of the file, if available")
    object_key: Optional[str] = Field(None, description="Object key of the file, if available")
    path: str = Field(..., description="Local path of the file")
    content: Optional[str] = Field(None, description="Content of the file, if available")
    display: str = Field(..., description="Display mode of the file (e.g., 'inline')")
    size: str = Field(..., description="Size of the file (e.g., 'medium')")
    for_id: str = Field(..., description="Associated ID for the file")
    language: Optional[str] = Field(None, description="Language of the file content, if applicable")
    mime: str = Field(..., description="MIME type of the file")



@cl.on_chat_start
async def on_chat_start():
    await cl.Message(content="Welcome to the Scheduling Agent! Through me you can handle your employee scheduling. How can I assist you today?").send()
    cl.user_session.set("chat_history", [])

@cl.on_message
async def main(message: cl.Message):
    chat_history = cl.user_session.get("chat_history")
    user_input = message.content
    print(user_input)

    try:

        # print keys of the message
        print("MESSAGE CONTENT")
        print(message.content)
        print("MESSAGE ELEMENTS")
        print(message.elements)


         # Processing images exclusively
        files = [file for file in message.elements]

        # only keep file name and path from files
        files = [{"name": file.name, "path": file.path} for file in files]

        print("--- Files ---")
        for file in files:
            print(file)
        print("------------------")

        msg = cl.Message(content="")
        await msg.send()

        async for chunk in agent_executor.astream_events({
            "input": user_input,
            "chat_history": chat_history,
            "recent_files": [HumanMessage(content=str([{"name": file["name"], "path": file["path"]} for file in files]))]
        }, version="v2"):
            
            # old version
            # async for chunk in agent_executor.astream({
            #     "input": user_input,
            #     "chat_history": chat_history})
            # assistant_message = response['output']
            # await cl.Message(content=assistant_message).send()

            print("--- New Chunk ---")
            print("Event:", chunk.get('event', 'No event'))
            # print("Data:", chunk.get('data', 'No data'))
            if chunk.get("data", None) is not None:
                print("Data keys:", chunk["data"].keys())
                # print data output and input
                print("Data output:", chunk["data"].get('output', 'No output'))
                print("Data input:", chunk["data"].get('input', 'No input'))
            print("Name:", chunk.get('name', 'No name'))
            print("------------------")
            if 'event' in chunk:
                if chunk['event'] == 'on_chat_model_stream':
                    if 'data' in chunk and 'chunk' in chunk['data']:
                        content = chunk['data']['chunk'].content
                        await msg.stream_token(content)
                elif chunk['event'] == 'on_tool_start':
                    tool_name = chunk['name']
                    await msg.stream_token(f"\nUsing tool: {tool_name}\n")
                elif chunk['event'] == 'on_tool_end':
                    if 'output' in chunk['data']:
                        output = chunk['data']['output']
                        await msg.stream_token(f"Tool output: {output}\n")
            elif 'output' in chunk:
                await msg.stream_token(chunk['output'])

        await msg.update()

        # Update chat history
        chat_history.append(HumanMessage(content=user_input))
        chat_history.append(AIMessage(content=msg.content))

        # update the chat history with the files as well
        chat_history.append(HumanMessage(content=str([{"name": file["name"], "path": file["path"]} for file in files])))
        cl.user_session.set("chat_history", chat_history)

    except Exception as e:
        logging.exception(e)
        await cl.Message(content=f"An error occurred: {e}").send()

@cl.on_chat_end
async def on_chat_end():
    print("The user disconnected!")

@cl.on_stop
async def on_stop():
    print("The user wants to stop the task!")
