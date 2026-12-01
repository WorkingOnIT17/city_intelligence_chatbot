from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langchain.chat_models import init_chat_model

from tool import get_weather
from tool import get_news


checkpointer = InMemorySaver()

tools = [get_weather,get_news]

llm = init_chat_model(model = "openai/gpt-oss-20b",model_provider="groq")

config = {"configurable": {"thread_id": "main_city_thread"}}

agent = create_agent(
    model = llm,
    tools = tools,
    system_prompt= "You are a helpful assistant. Answer using the provided tools when needed.",
    checkpointer= checkpointer,
    middleware=[
        SummarizationMiddleware(
            model = llm , 
            trigger = ("tokens",2000),
            keep = ("messages", 10)
        )
    ]
)
