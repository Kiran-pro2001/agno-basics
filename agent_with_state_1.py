from agno.agent import Agent
from agno.models.google import Gemini 
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb


# load the api keys
load_dotenv()

# create a model
llm = Gemini("gemini-2.5-flash")

# build a db 
db = SqliteDb(db_file="session_state_db/temp.db")


# give a session id and user id 
session_id = "1"
user_id = "user_a"


# create a session state 
user_info = {
    "name":"Er. Kiran Kumar", 
    "age": 23
}

# build an agent 
agent = Agent(
    model=llm,
    name = "agent_with_state",

    session_id= session_id, 
    user_id= user_id,

    db = db, 

    stream=True, 
    markdown=True, 

    session_state = user_info,  # this is not working for me
    add_session_state_to_context=True,  
)


# agent.print_response(
#     input = "Can you tell me my name and my age?",
#     session_state={"name": "Elon Musk", "age": 45}
# )


# to read the session_state 
print(agent.get_session_state(session_id))  # output - {'name': 'Elon Musk', 'age': 45}