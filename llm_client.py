import json
import os

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_deepseek import ChatDeepSeek

load_dotenv()

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def load_config(config_path: str = None) -> dict:
    target_path = Path(config_path) if config_path else BASE_DIR / "config.json"
    with open(target_path, "r") as file:
        return json.load(file)

def get_llm():
  config = load_config()
  provider = config["provider"]
  print('='*60,"\n",provider,"\n",'='*60)
  print(f'http://{os.getenv("LOCAL_LLM_HOST_URI")}:1234/v1')
  if (provider == "openai"):
    return ChatOpenAI(
      model = config["openai"]["model"],
      temperature = config["openai"]["temperature"],
      max_tokens = config["openai"]["max_tokens"],
      api_key = os.getenv("OPENAI_API_KEY"),
      base_url=f'http://{os.getenv("LOCAL_LLM_HOST_URI")}:1234/v1'
    )

  elif (provider == "gemini"):
    return ChatGoogleGenerativeAI (
      model=config["gemini"]["model"],
      temperature=config["gemini"]["temperature"],
      max_output_tokens=config["gemini"]["max_output_tokens"],
      api_key= os.getenv("GEMINI_API_KEY"),
    )

  elif (provider == "antropic"):
    return ChatAnthropic(
      model=config["anthropic"]["model"],
      temperature=config["anthropic"]["temperature"],
      max_tokens=config["anthropic"]["max_tokens"],
      api_key= os.getenv("ANTHROPIC_API_KEY")
    )

  elif (provider == "deepseek"):
    return ChatDeepSeek(
      model=config["deepseek"]["model"],
      temperature=config["deepseek"]["temperature"],
      max_tokens=config["deepseek"]["max_tokens"],
      api_key=os.getenv("DEEPSEEK_API_KEY")
    )
  elif (provider=="ollama"):
      return ChatOllama(
      model=config["ollama"]["model"],
      temperature=config["ollama"]["temperature"],
      num_predict=config["ollama"]["max_tokens"],
      base_url=f"http://{os.getenv('LOCAL_LLM_HOST_URI')}:{os.getenv('LOCAL_LLM_HOST_PORT')}"
      )

  else:
    raise ValueError("Unsupported Provider")
if __name__=="__main__":
  print(get_llm().invoke("Hello"))