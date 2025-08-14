from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.sqlite import SqliteSaver 
from langgraph.graph import add_messages
import os
from dotenv import load_dotenv
import sqlite3

# Load variables from .env
load_dotenv()

llm = ChatGroq(
    model="llama3-70b-8192",  # You can also try "mixtral-8x7b-32768"
    temperature=0
)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state : ChatState):
    #take the user query from state
    messages=state['messages']
    #send to llm
    response = llm.invoke(messages)
    #response stored in state
    return {'messages' : [response]}

conn = sqlite3.connect(database='chatbot.db', check_same_thread=False)
#checkpoint
checkpointer = SqliteSaver(conn=conn)

graph = StateGraph(ChatState)

graph.add_node('chat_node',chat_node)
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node',END)

chatbot = graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint.config['configurable']['thread_id'])

    return list(all_threads)
