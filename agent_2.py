# using google gemini - free usage 

from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
import os
from agno.db.sqlite import SqliteDb

# Load environment variables
load_dotenv()

# Safety check
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Define Gemini Model (FREE & FAST)
llm = Gemini()

# create a database 
db = SqliteDb(db_file="chat_history.db")

# Build the Agent
agent = Agent(
    name="my_gemini_agent",
    model=llm,
    markdown=True,  # good markdown format 
    stream=True,  # chatgpt like response , also can be added in to the input 

    db = db, 
    session_id="session_1",
    user_id="user1",
    add_history_to_context=True,
    num_history_runs=5,   
)

# Run the Agent
agent.print_response(
    input="Generate a 100 word summary on the current scenario of Gen AI in the world"
)

agent.print_response(
    input="Tell me what topic am I talking about?"
)


# Brain Component -- Adding LLM -- For Reasoning & Cognitive Ability. 


# Memory Component -- chat history/conversational history --- session  -- session id 

'''

user -- user_id (unique)
session -- session_id (unique)
run -- run_id (unique)

'''

