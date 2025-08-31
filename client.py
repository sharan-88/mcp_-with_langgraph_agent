from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import ToolNode,tools_condition
import os
from typing import Annotated
from langchain.chat_models import init_chat_model
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
import asyncio

async def main():
    from langchain_google_genai import ChatGoogleGenerativeAI

    llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    api_key="AIzaSyCKe9J2cwEzVnsp-MNU-xJxf255_hWAVzE",  # Make sure key is set
    temperature=0,
    )

    server ={
        "math": {
        "commond": "python",
        "args": ["C:\\Users\\Sharana Basava\\Desktop\\@pratice\\semantic_search\\math_server.py"],
        "transport": "stdio"
    },
        "weather":{
            "url":"http://localhost:8000/mcp",
            "transport":"streamable_http"
        }
    }
    client = MultiServerMCPClient(server)
    tools =await client.get_tools()

    class State(TypedDict):
        messages: Annotated[list, add_messages]

    llm_with_tools = llm.bind_tools(tools)


    async def chatbot(state:State):
        response = llm.bind_tools(tools).invoke(state["messages"])    
        return {"messages": state["messages"] + [response]}

    builder =StateGraph(State)

    builder.add_node(chatbot)
    tool_node = ToolNode(tools)

    builder.add_node("tools", tool_node)

    builder.add_conditional_edges(
        "chatbot",
        tools_condition,
    )
    # Any time a tool is called, we return to the chatbot to decide the next step
    builder.add_edge("tools", "chatbot")
    builder.add_edge(START, "chatbot")

    graph = builder.compile()
    result = await  graph.ainvoke({"messages": [{"role": "user", "content": "What's the square root of 12?"}]})
    print(result)

if __name__ == "__main__":
    asyncio.run(main())