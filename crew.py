from crewai import Crew
from agents import diet_agent, workout_agent, motivation_agent
from tasks import diet_task, workout_task, motivation_task

def run_weightgpt_crew(user_data):
    tasks = [
        diet_task(diet_agent, user_data),
        workout_task(workout_agent, user_data),
        motivation_task(motivation_agent)
    ]

    crew = Crew(
        agents=[diet_agent, workout_agent, motivation_agent],
        tasks=tasks,
        verbose=True
    )

    return crew.kickoff()
