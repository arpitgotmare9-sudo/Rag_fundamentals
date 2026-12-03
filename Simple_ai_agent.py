from langchain_core.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path
import requests
from langchain_community.tools import DuckDuckGoSearchRun
load_dotenv()

script_dir = Path(__file__).resolve().parent
load_dotenv(dotenv_path=script_dir / "env.env")


model=ChatGroq(
    model="openai/gpt-oss-120b"
)

search_tool=DuckDuckGoSearchRun()

results=search_tool.invoke('Top Goal scorer of football')
#print(results)
from langchain.agents import create_agent

agent=create_agent(

    model=model,
    tools=[search_tool],
    system_prompt="You are a helpful assistant. Use the available tools to answer user questions step by step."
)

responce=agent.invoke({
    'messages':[
        {'role':'user','content':'Top scorer of football only the name'}
    ]
})

print(responce["messages"][-1].content)