from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()

@tool
def Calculator(a:float, b:float) -> str:
    """useful for performing basic arithmetic calculations with numbers"""
    print("tool working")
    return f"The sum of {a} and {b} is {a+b}"

def main():
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    tools = [Calculator]
    agent_executor = create_react_agent(model, tools)

    print("Welcome")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input == "quit":
            break
        
        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]},
            stream_mode="values"
        ):
            if "messages" in chunk:
                # Get the last message in the chunk
                last_message = chunk["messages"][-1]
                # Only print if it's from the assistant
                if isinstance(last_message, AIMessage) and last_message.content:
                    print(last_message.content, end="", flush=True)
        print()
         
if __name__ == "__main__":
    main()