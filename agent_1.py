# Using OpenAI Model -- I need to buy it, or else the Google Gemini one. 

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv

# load keys to environment 
load_dotenv()


# define the llm  -- set the model 
llm = OpenAIChat(id="gpt-5-mini")

# build the agent 
agent = Agent(
    name = "my_agent", # just added the brain 
    model = llm,

    markdown=True # for output formatting 
)

agent.print_response(input="Generate a 200 word summary on the current scenario of Gen AI in the world ")

# this will work, if I buy the OpenAI API Key