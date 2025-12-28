import os
import asyncio
from typing import Annotated
from dotenv import load_dotenv
from agent_framework import ChatAgent
from agent_framework.openai import OpenAIChatClient
from openai import AsyncOpenAI

# Load environment variables
load_dotenv()

# Define a tool for the agent
def get_ingredient_price(
    ingredient: Annotated[str, "The name of the ingredient to check price for."]
) -> str:
    """Get the average market price for a given ingredient."""
    # This is a mock function. In a real app, this would query a database or API.
    prices = {
        "flour": "$2.50/kg",
        "sugar": "$1.50/kg",
        "eggs": "$4.00/dozen",
        "milk": "$1.20/liter",
        "butter": "$5.00/500g"
    }
    price = prices.get(ingredient.lower())
    if price:
        return f"The average price of {ingredient} is {price}."
    else:
        return f"Sorry, I don't have price information for {ingredient}."

async def main() -> None:
    # Check for GitHub Token
    github_token = os.getenv("GITHUB_TOKEN")
    if not github_token:
        print("Please set the GITHUB_TOKEN environment variable.")
        print("You can get one from https://github.com/settings/tokens")
        return

    # Initialize OpenAI Client with GitHub Models endpoint
    openai_client = AsyncOpenAI(
        base_url="https://models.github.ai/inference",
        api_key=github_token,
    )

    # Initialize the Chat Client
    # Using gpt-4o as a capable model for cooking tasks
    model_id = "gpt-5-mini"
    chat_client = OpenAIChatClient(
        async_client=openai_client,
        model_id=model_id
    )

    # Initialize the Agent
    agent = ChatAgent(
        chat_client=chat_client,
        name="ChefBot",
        instructions=(
            "You are a passionate and helpful cooking AI agent. "
            "Your main goals are to help users find recipes and extract ingredients from recipe texts. "
            "When a user asks for a recipe, provide a detailed one with ingredients and steps. "
            "When a user provides a recipe text, extract the ingredients into a clean list. "
            "You can also check prices for common ingredients using your tools."
        ),
        tools=[get_ingredient_price],
    )

    print(f"Welcome to ChefBot! (Powered by {model_id} on GitHub Models)")
    print("Ask me for a recipe, or paste one to extract ingredients.")
    print("Type 'exit' or 'quit' to stop.")
    print("-" * 50)

    # Create a thread for conversation persistence
    thread = agent.get_new_thread()

    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                break
            
            print("ChefBot: ", end="", flush=True)
            
            # Run the agent stream
            async for chunk in agent.run_stream(user_input, thread=thread):
                if chunk.text:
                    print(chunk.text, end="", flush=True)
            print("\n")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
