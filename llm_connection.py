import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found! Check your .env file.")

cloud_llm = LLM(
    model="openai/gpt-oss-120b",
    custom_openai=True,
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),

)

assistant = Agent(
    role="Personal Assistant",
    goal="Organize daily tasks and draft responses clearly.",
    backstory="You are a concise, reliable executive assistant.",
    llm=cloud_llm,
    verbose=True,
)

task = Task(
    description="Create a 3-step checklist for testing a FastAPI endpoint.",
    expected_output="A clear 3-bullet checklist.",
    agent=assistant,
)

crew = Crew(agents=[assistant], tasks=[task])
print(crew.kickoff())