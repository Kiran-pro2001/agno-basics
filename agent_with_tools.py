from agno.agent import Agent 
from agno.models.google import Gemini 
from dotenv import load_dotenv 
from agno.tools.duckduckgo import DuckDuckGoTools  # DuckDuckGoTools is a toolkit  -- multiple tools are working into it


# load the api key
load_dotenv()

# create the model
llm = Gemini()

# create the web search tool
web_search = DuckDuckGoTools()

# create the agent 
agent = Agent(
    name = "agent_with_web_search",
    model = llm, 
    stream = True, 
    markdown= True, 

    tools=[web_search],
    instructions="You are an expert in searching web, You have access to web search tool to get the latest information. "
     
)


agent.print_response(
    input="Get me top 5 headlines regarding India, give reference link to visit and resources?"
)

agent.print_response(
    input="Give me news regarding Pakistan Afghanistan conflict?"
)