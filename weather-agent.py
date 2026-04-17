import asyncio
import os
import requests
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import FunctionTool

os.environ['GOOGLE_API_KEY'] = os.getenv('GOOGLE_API_KEY', '')

def get_weather(location: str) -> str:
    geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={location}&count=1&format=json").json()
    lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]
    w = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code&timezone=auto").json()
    return f"{location}: {w['current']['temperature_2m']}°C, code {w['current']['weather_code']}"

async def main():
    agent = Agent(name="weather", model="gemini-2.0-flash", tools=[FunctionTool(func=get_weather)])
    runner = InMemoryRunner(agent=agent, app_name="weather")
    events = await runner.run_debug(input("You > "))
    for e in events:
        if hasattr(e, 'model_response') and e.model_response:
            print("Agent >", e.model_response.text)

asyncio.run(main())
