from google.adk.agents.llm_agent import Agent

def get_current_time(city: str) -> dict:
    """Get the current time in a city"""
    return {"status": "success", "city": city, "current_time": "2024-06-01 12:00:00"}


root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[get_current_time]
)
