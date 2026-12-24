# from langchain_openai import ChatOpenAI
# from langchain_anthropic import ChatAnthropic
from langchain_ollama import ChatOllama
# from dotenv import load_dotenv
# load_dotenv()

def pick_llm(level: str):
    """Picks the appropriate local Ollama LLM based on task complexity."""
    level = level.lower()

    if level == "low":
        return ChatOllama(model="qwen3:4b", temperature=0, reasoning=False)
    elif level in ("medium", "high"):
        return ChatOllama(model="qwen3:4b", temperature=0, reasoning=True)
    elif level == "claude":
        return ChatOllama(model="llama3.2:3b", temperature=0)
    else:
        raise ValueError(f"Unsupported level: {level}")