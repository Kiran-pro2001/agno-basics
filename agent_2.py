# using google gemini - free usage 

from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
import os
from agno.db.sqlite import SqliteDb
from textwrap import dedent   # remove whitespaces 
from agno.tools.duckduckgo import DuckDuckGoTools

# Load environment variables
load_dotenv()

# Safety check
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Define Gemini Model (FREE & FAST)
llm = Gemini()

# create a database 
db = SqliteDb(db_file="chat_history.db")

# create tool for web_search
web_search = DuckDuckGoTools()  #make the objet of this class

def add_key_point(session_state: dict, point: str) -> str:
    """
    Tool to add key points to the session state 
    """
    # fetch the list 
    points_list = session_state["key_points"]
    # add point to the points list 
    points_list.append(point)
    return f"{point} added to the session state"

# Build the Agent
agent = Agent(
    name="my_gemini_agent",
    model=llm,
    markdown=True,  # good markdown format 
    stream=True,  # chatgpt like response , also can be added in to the input 

    db = db, 
    session_id="session_2",
    user_id="user1",
    add_history_to_context=True,
    num_history_runs=5, 

    session_state= {"key_points": []}, 
    tools = [add_key_point, web_search],
    instructions=dedent(
                    """ 
                        You are an expert assitant. Your tasks is to - 
                        1. Create summary on the topic and stick to the word count if provided.
                        2. You have the capability to access the web using web_search tool. Try to generate summary with the latest information.  
                        3.You have access to a tool called as "add_key_point" which adds a key_point from the summary to the session state. 
                        4. Add key point only when asked for. 
                        5. The summary created should include both advantages and disadvantages.  
                    """),
    add_session_state_to_context=True, 

)

# Run the Agent
agent.print_response(
    input="Generate a 300 word summary on the topic : 'AI Agents and its future'. Use the latest information to generate the response.I want only the latest news "
)
agent.print_response("Add key points from the summary generated above. The number of points depends on the summary.")

agent.print_response(
    input="Tell me what topic am I talking about?"
)
agent.print_response(
    "List down the key points from the recent summary generated, in proper format"
)

# print the session state
print(agent.get_session_state("session_2"))

# Brain Component -- Adding LLM -- For Reasoning & Cognitive Ability. 


# Memory Component -- chat history/conversational history --- session  -- session id 

'''

user -- user_id (unique)
session -- session_id (unique)
run -- run_id (unique)

'''

