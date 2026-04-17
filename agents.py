import asyncio
import os
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search, AgentTool
from dotenv import load_dotenv

load_dotenv()
os.environ['GOOGLE_API_KEY'] = os.getenv('API_KEY', '')

# ============ SUB AGENTS ============

weather_agent = Agent(
    name="weather_agent",
    model="gemini-2.0-flash",
    description="Get weather information for any destination.",
    instruction="Use google_search to find current weather, temperature, and conditions for the location mentioned.",
    tools=[google_search]
)

flight_agent = Agent(
    name="flight_agent",
    model="gemini-2.0-flash",
    description="Find flight options and prices between cities.",
    instruction="Use google_search to find flight options, prices, and airlines for the route mentioned.",
    tools=[google_search]
)

hotel_agent = Agent(
    name="hotel_agent",
    model="gemini-2.0-flash",
    description="Find hotels and accommodation options.",
    instruction="Use google_search to find hotels, their prices, ratings, and locations for the destination mentioned.",
    tools=[google_search]
)

# ============ MASTER AGENT ============

travel_planner = Agent(
    name="travel_planner",
    model="gemini-2.0-flash",
    description="Coordinate weather, flight, and hotel agents to plan complete trips.",
    instruction="""You are a travel coordinator. When user asks about a trip:
- Call weather_agent for weather info
- Call flight_agent for flight options  
- Call hotel_agent for accommodation

Combine all responses into a complete travel plan.""",
    tools=[
        AgentTool(agent=weather_agent),
        AgentTool(agent=flight_agent),
        AgentTool(agent=hotel_agent)
    ]
)

async def main():
    runner = InMemoryRunner(agent=travel_planner, app_name="travel_planner")
    query = input("You > ")
    events = await runner.run_debug(query)
    for e in events:
        if hasattr(e, "content") and e.content:
            for part in getattr(e.content, "parts", []):
                if hasattr(part, "text"):
                    print("\nAgent >", part.text)
                
            
        

    
if __name__ == "__main__":
    asyncio.run(main())
