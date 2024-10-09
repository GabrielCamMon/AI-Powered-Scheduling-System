import chainlit as cl
from tool_agent import agent_executor
import logging
from langchain_core.messages import AIMessage, HumanMessage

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
        msg = cl.Message(content="")
        await msg.send()

        async for chunk in agent_executor.astream_events({
            "input": user_input,
            "chat_history": chat_history
        }, version="v2"):
            
            # old version
            # async for chunk in agent_executor.astream({
            #     "input": user_input,
            #     "chat_history": chat_history})
            # assistant_message = response['output']
            # await cl.Message(content=assistant_message).send()

            print(chunk)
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
