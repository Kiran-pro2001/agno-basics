# add items to a shopping list 

from agno.agent import Agent
from agno.models.google import Gemini 
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb


# load the api keys
load_dotenv()

# create a model
llm = Gemini("gemini-2.5-flash")

# build a db 
db = SqliteDb(db_file="session_state_db/shopping.db")


# give a session id and user id 
session_id = "1"
user_id = "user_a"



# define a tool -- basically a function to add items to shopping list 
def add_item(session_state: dict, item: str) -> str:
    """
    Add an item to the shopping list 
    """
    shopping_list = session_state["shopping_list"]
    shopping_list.append(item)
    return f"The shopping list is now {session_state["shopping_list"]}"



# create an agent 
agent = Agent(
    model=llm,
    name = "agent_with_state",

    session_id= session_id, 
    user_id= user_id,

    db = db, 

    stream=True, 
    markdown=True, 

    session_state = {"shopping_list": []},  
    instructions="You are an expert in maintaining shopping lists. You have access to shopping list: {shopping_list}",
    tools=[add_item]
)

agent.print_response("Add milk to the shopping list ")
print(f"The session state is : {agent.get_session_state(session_id)}")

agent.print_response("Add eggs and bread to my shopping list")
print(f"The session state is : {agent.get_session_state(session_id)}")