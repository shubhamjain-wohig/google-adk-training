import asyncio
import os
from google.adk.agents import Agent
from google.adk.agents.sequential_agent import SequentialAgent
from google.adk.runners import InMemoryRunner
from dotenv import load_dotenv

load_dotenv()
os.environ['GOOGLE_API_KEY'] = os.getenv('API_KEY', '')

research_agent = Agent(
    name="research_agent",
    model="gemini-2.0-flash",
    description="Research a topic and gather key facts.",
    instruction="""You are a research assistant. Research the given topic and provide key facts and information.
    Format your response with a 'RESEARCH:' prefix."""
)

writer_agent = Agent(
    name="writer_agent",
    model="gemini-2.0-flash",
    description="Write content based on research.",
    instruction="""You are a content writer. Use the research provided to write a well-structured article.
    Format your response with a 'ARTICLE:' prefix."""
)

editor_agent = Agent(
    name="editor_agent",
    model="gemini-2.0-flash",
    description="Edit and polish the final content.",
    instruction="""You are an editor. Review the article and improve clarity, grammar, and flow.
    Format your response with a 'FINAL:' prefix."""
)

content_pipeline = SequentialAgent(
    name="content_pipeline",
    description="Sequential pipeline: Research -> Write -> Edit",
    sub_agents=[research_agent, writer_agent, editor_agent]
)

async def main():
    runner = InMemoryRunner(agent=content_pipeline, app_name="content_pipeline")
    query = input("Topic > ")
    events = await runner.run(query, user_id="user_1")
    for e in events:
        if hasattr(e, "content") and e.content:
            for part in e.content.parts:
                if hasattr(part, "text") and part.text:
                    print(part.text)

if __name__ == "__main__":
    asyncio.run(main())
