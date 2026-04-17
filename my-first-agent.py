import asyncio
import os
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from dotenv import load_dotenv

load_dotenv()
os.environ['GOOGLE_API_KEY'] = os.getenv('API_KEY', '')

flight_agent = Agent(
    name="flight_agent",
    model="gemini-2.0-flash",
    description="An agent that can search for flight information using Google Search.",
    tools=[google_search]
)

async def main():
    runner = InMemoryRunner(agent=flight_agent)
    events = await runner.run_debug("What are the best flight options from New York to San Francisco next week?")
    
    


if __name__ == "__main__":
      asyncio.run(main())