from langchain.tools import tool
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from openai import OpenAI
client = OpenAI(
    # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx",
    api_key='sk-6b1278a980a7447abc74ed31f17c4d72',
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)


model = init_chat_model(
    "qwen3-max",
    temperature=0.7,
    timeout=30,
    max_tokens=1000,
)
@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Results for: {query}"

@tool
def get_weather(location: str) -> str:
    """Get weather information for a location."""
    return f"Weather in {location}: Sunny, 72°F"


agent = create_agent(model, tools=[search, get_weather])
res=agent.invoke("What is the weather like in New York City?")
print(res)
print("ceshi测试")
