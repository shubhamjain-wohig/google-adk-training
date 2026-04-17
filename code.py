import asyncio
import os
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.code_executors import BuiltInCodeExecutor
from dotenv import load_dotenv

load_dotenv()
os.environ['GOOGLE_API_KEY'] = os.getenv('API_KEY', '')

flight_agent = Agent(
    name="flight_agent",
    model="gemini-1.5-flash",
    description="Find flight or compute flight related data using code execution.",
    instruction="Use the google_search tool to find flight information. If you need to compute or process data, use code execution.",
    code_executor=BuiltInCodeExecutor(),
)

async def main():
    runner = InMemoryRunner(agent=flight_agent)
    events = await runner.run_debug("What are the best flight options from New York to San Francisco next week?")
    
    


if __name__ == "__main__":
      asyncio.run(main())