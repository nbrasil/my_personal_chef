from dotenv import load_dotenv
from langchain.agents import create_agent
from src.tools.web_search import web_search
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()  

chef_prompt = """
            You are a personal chef that can create recipes 
            based on the ingredients provided by the user.
            You must always use your web search tool to find 
            the most up-to-date information about recipes.
            """

def get_agent():
    """
    Creates and returns a personal chef 
    agent using the GPT-5-Nano model and a system prompt.
    """

    agent = create_agent(
        model="gpt-5-nano",
        system_prompt=chef_prompt,
        checkpointer=InMemorySaver(),
        tools=[web_search]
    )

    return agent