# In this, how to create multiple sessions in one user 


from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
import os
from agno.db.sqlite import SqliteDb # Store locally 


# load the api key to env
# Load environment variables
load_dotenv()

# Safety check
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# create the model 
# Define Gemini Model (FREE & FAST)
llm = Gemini("gemini-2.5-flash")

"""
# Keep changing the model, as their is the limit set for each model in one minute. 


"gemini-2.5-pro"

"gemini-2.5-flash"

"gemini-2.5-flash-lite"

"gemini-2.0-flash"
"""



# add user id 
user_id = "user1"
# session_id = "session_123"  

# create a database 
db = SqliteDb(
    db_file="chat_history_db/demo.db"  # in this folder - chat_history_db, there will be a demo.db file 
)


# Build the Agent
agent = Agent(
    name="agent_with_memory",
    model=llm,
    markdown=True,  # good markdown format 
    stream=False,  # chatgpt like response , also can be added in to the input


    # session_id=session_id,
    add_history_to_context=True,
    num_history_runs=5,
    db=db
)

# print(agent.session_id)



# make multiple sessions 
session_transformer = "session_transformer"
session_rag = "session_rag"




# conversation - 1 : about the transformer  -- > session_id = session_transformer 
# consider like, what we do in chatgpt -- one chat for the one topic, hence sepearate session id for one. 
# agent.print_response(
#     input="Hi, Can you tell me about the transformer architecture in 100 words, make it simple? ", session_id=session_transformer
#     )




# agent.print_response(
#     input="What is self attention. Explain in simple paragraph.",
#     session_id=session_transformer
# )


# agent.print_response(
#     input="What is this conversation all about?",
#     session_id=session_transformer
# )

# see all chats 
# messages = agent.get_chat_history(session_transformer)
# for message in messages:
#     # print(message)
#     role,content = message.role, message.content 
#     if role == "system":
#         continue 
#     else:
#         print(f"Role: {role}, Message: {content}")






# conversation - 2: about rag --> session_id = session_rag 

# agent.print_response(
#     input= "Hi, what is RAG, explain in easy words?",
#     session_id=session_rag
# )

# agent.print_response(
#     input="Tell me the used case of RAG in industry?",
#     session_id=session_rag
# )

# agent.print_response(
#     input="Can you tell me what exactly we are talking about?",
#     session_id=session_rag
# )

agent.print_response(
    input="Can you list down the advantages of RAG you talked about earlier. Only list down from previous chat. ",
    session_id=session_rag
)


print()
print()




print("====================== Transformer Messages ====================")
# see all chats 
messages_1 = agent.get_chat_history(session_transformer)
for message in messages_1:
    role, content = message.role, message.content 
    if role == "system":
        continue
    else:
        print(f"Role: {role}, Message: \n{content}")






print()
print()


print("====================== RAG Messages ====================")
# see all chats 
messages_2 = agent.get_chat_history(session_rag)
for message in messages_2:
    role, content = message.role, message.content 
    if role == "system":
        continue
    else:
        print(f"Role: {role}, Message: \n{content}")
