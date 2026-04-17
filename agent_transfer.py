import asyncio
import os
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search, AgentTool
from dotenv import load_dotenv

load_dotenv()
os.environ['GOOGLE_API_KEY'] = os.getenv('API_KEY', '')

customer_support = Agent(
    name="customer_support",
    model="gemini-2.0-flash",
    description="General customer support agent. Transfer to specialist if needed.",
    instruction="""You are a customer support agent. Handle general queries.
    If the user asks about flights, transfer to flight_specialist.
    If the user asks about hotels, transfer to hotel_specialist.
    If the user asks about weather, transfer to weather_specialist.
    Otherwise handle the query yourself."""
)

flight_specialist = Agent(
    name="flight_specialist",
    model="gemini-2.0-flash",
    description="Flight booking specialist.",
    instruction="""You are a flight booking specialist.
    Help users find and book flights. Use google_search if needed.
    If user asks about hotels or weather, tell them to ask the general agent.""",
    tools=[google_search],
    disallow_transfer_to_peers=True
)

hotel_specialist = Agent(
    name="hotel_specialist",
    model="gemini-2.0-flash",
    description="Hotel booking specialist.",
    instruction="""You are a hotel booking specialist.
    Help users find and book hotels. Use google_search if needed.
    If user asks about flights or weather, tell them to ask the general agent.""",
    tools=[google_search],
    disallow_transfer_to_peers=True
)

weather_specialist = Agent(
    name="weather_specialist",
    model="gemini-2.0-flash",
    description="Weather information specialist.",
    instruction="""You are a weather information specialist.
    Provide weather updates. Use google_search if needed.
    If user asks about flights or hotels, tell them to ask the general agent.""",
    tools=[google_search],
    disallow_transfer_to_peers=True
)

for agent in [flight_specialist, hotel_specialist, weather_specialist]:
    agent.add_related_agent(customer_support)

customer_support.add_related_agents([
    flight_specialist, hotel_specialist, weather_specialist
])

async def main():
    runner = InMemoryRunner(agent=customer_support, app_name="support")
    query = input("You > ")
    events = await runner.run(query, user_id="user_1")
    for e in events:
        if hasattr(e, "content") and e.content:
            for part in e.content.parts:
                if hasattr(part, "text") and part.text:
                    print("\nAgent >", part.text)

if __name__ == "__main__":
    asyncio.run(main())
