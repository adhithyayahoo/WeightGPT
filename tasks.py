from crewai import Task

def diet_task(agent, user_data):
    return Task(
        description=f"""
        User Details:
        Age: {user_data['age']}
        Gender: {user_data['gender']}
        BMI: {user_data['bmi']} ({user_data['status']})
        Goal: {user_data['goal']}

        Provide a simple Indian diet plan.
        """,
        agent=agent
    )

def workout_task(agent, user_data):
    return Task(
        description=f"""
        User BMI: {user_data['bmi']}
        Goal: {user_data['goal']}

        Suggest a beginner-friendly home workout plan.
        """,
        agent=agent
    )

def motivation_task(agent):
    return Task(
        description="Give one short motivational tip for weight fitness journey.",
        agent=agent
    )
