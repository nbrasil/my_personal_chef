from src.agent.agent_creator import get_agent
from langchain.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()  

def main():
    """
    Main function to run the personal chef agent.
    """
    print(
        "Olá! Sou seu agente de chef pessoal.\n" \
        "Digite os ingredientes que você tem e eu encontrarei "\
        "uma receita para você.\n"
        )
    agent = get_agent()
    config = {"configurable": {"thread_id": "1"}}

    while True:
        user_input = input("User: ")
        user_message = HumanMessage(content=user_input)

        response =agent.invoke(
            {"messages": [user_message]},
            config
        )

        print(f"\nAgent: {response['messages'][-1].content}\n")
    

if __name__ == "__main__":
    main()