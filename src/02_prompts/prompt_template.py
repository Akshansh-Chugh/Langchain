from pathlib import Path
import sys

project_root= Path(__file__).resolve().parents[2]

if project_root not in sys.path:
    sys.path.insert(0,str(project_root))

from langchain_core.prompts import PromptTemplate
from llm_client import get_llm
from utils.helpers import print_title, print_separator

def main():
    print_title(" Prompt Templete ")
    llm=get_llm()

    prompt_template= PromptTemplate(
        template= """You are an expert {profession}.Explain the concept of {topic} in simple words.keep it simple and under {word_limit} words""",
        input_variables=["profession","topic","word_limit"]
    )

    prompt = prompt_template.invoke(
        {
            "profession":"AI Enginner",
            "topic":"Any 15 questions to ask in Interview as numbered list",
            "word_limit": 200
        }
    )
    result= llm.bind(stop=["12."]).invoke(prompt)
    # llm.invoke(prompt)
    print(result.content)


if __name__=="__main__":
    main()
    
