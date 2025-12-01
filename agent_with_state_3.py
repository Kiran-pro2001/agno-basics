from agno.agent import Agent 
from agno.models.google import Gemini 
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb

#load the api keys 
load_dotenv()

# create llm
llm = Gemini()

# create db 
db = SqliteDb(db_file="session_state_db/shopping.db")


session_id = "2"
user_id = "user_a"

# define a tool that adds items to shopping list 
def add_item(session_state: dict, item: str) -> str:
    """
    Add an item to the shopping list 
    """
    #lowercase the item
    item = item.lower()
    # fetch the shopping list 
    shopping_list = session_state["shopping_list"]
    # check if item in list or not 
    if item in shopping_list: 
        return f"{item} already in shopping list."
    else:
        shopping_list.append(item)
        return f"{item} added to the shopping list.o"
    
# define tool to remove item from shopping list 
def remove_item(session_state: dict, item: str) -> str:
    """
    Removes an item from the shopping list for the items i have already purchased
    """
    # lowercase the item 
    item = item.lower()
    # fetch the shopping list 
    shopping_list = session_state["shopping_list"]
    # check item in list or not 
    if item not in shopping_list:
        return f"{item} not in shopping list. Add the item first"
    else:
        # remove the item from the shopping list 
        shopping_list.remove(item)  # remove -- the first instace it gets removed. 
        return f"{item} removed from the shopping list. "

# define tool to read items from the list 
def list_items(session_state: dict, item: str) -> str:
    """
    List down all the items in shopping list 
    """
    # check whether shopping list is empty or not 
    shopping_list = session_state["shopping_list"]

    if shopping_list: 
        # if item is present
        list_of_items = "\n".join([f"- {item}" for item in shopping_list ]) # like a bullet list 
        return f"The shopping list is : {list_of_items}"
    else:
        return "The shopping list is empty"



# Define tool to clear the list 
def clear_list(session_state: dict, item: str) -> str:
    """
    Clears the shoppinglist of all the items and gives you empty list
    """
    shopping_list = session_state["shopping_list"]
    shopping_list.clear()
    return "Cleared the shopping list of all items"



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
    instructions="Your job is to manage shopping lists.You start off with an empty list and you can add item to the list, remove item from the list if I have already bought them , list items in the list, or clear the list of all the items.",
    tools=[add_item, remove_item, clear_list, list_items]
)

agent.print_response("Can you tell me what is on the shopping list?")
print(f"The session state is : {agent.get_session_state(session_id)}")

agent.print_response("Add milk to the shopping list ")
print(f"The session state is : {agent.get_session_state(session_id)}")

agent.print_response("Add eggs and bread to my shopping list ")
print(f"The session state is : {agent.get_session_state(session_id)}")

agent.print_response("I have bought milk and eggs")
print(f"The session state is : {agent.get_session_state(session_id)}")

agent.print_response("What is on my list?")
print(f"The session state is : {agent.get_session_state(session_id)}")

agent.print_response("Clear everything from the shopping list, and add butter and curd to the list")
print(f"The session state is : {agent.get_session_state(session_id)}")


agent.print_response("Remove oranges from the shopping list ")
print(f"The session state is : {agent.get_session_state(session_id)}")