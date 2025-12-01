# Now storing in file in json format, instead of inmemory database


from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
import os
from agno.db.json import JsonDb # Stored in System RAM


# load the api key to env
# Load environment variables
load_dotenv()

# Safety check
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# create the model 
# Define Gemini Model (FREE & FAST)
llm = Gemini()

# add session id
session_id = "session_1"

# create a database 
db = JsonDb(
    db_path="chat_history_db",
    session_table="session_history",
)


# Build the Agent
agent = Agent(
    name="agent_with_memory",
    model=llm,
    markdown=True,  # good markdown format 
    stream=True,  # chatgpt like response , also can be added in to the input


    session_id=session_id,
    add_history_to_context=True,
    num_history_runs=10,
    db=db
)

print(agent.session_id)

# give inputs to the agent 
agent.print_response(
    input="Hi, My name is Kiran Kumar"
)

agent.print_response(
    input="Can you tell me my name?"
)

agent.print_response(
    input="Tell me a joke that is funny?"
)

agent.print_response(
    input="Generate a paragraph on Machine Learning"
)

agent.print_response(
    input="Tell me what is my name?"
)



# see all your chats 
# print(agent.get_chat_history(session_id))  # it provides list of messages 

messages = agent.get_chat_history(session_id)
for message in messages:
    # print(message)
    role,content = message.role, message.content 
    if role == "system":
        continue 
    else:
        print(f"Role: {role}, Message: {content}")