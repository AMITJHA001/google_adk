from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3.5-flash',
    name='research_agent',
    description='An AI research assistant',
    instruction="""
    You are an expert research assistant.
    Help users research topics and provide
    structured, informative answers.
    """,
)
