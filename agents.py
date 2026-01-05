from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

diet_agent = Agent(
    role="Diet Planner",
    goal="Create simple Indian diet plans",
    backstory="Expert Indian nutrition advisor",
    llm=llm,
    verbose=True
)

workout_agent = Agent(
    role="Fitness Trainer",
    goal="Suggest beginner-friendly home workouts",
    backstory="Certified fitness coach",
    llm=llm,
    verbose=True
)

motivation_agent = Agent(
    role="Motivational Coach",
    goal="Motivate users to stay consistent",
    backstory="Positive mindset coach",
    llm=llm,
    verbose=True
)
