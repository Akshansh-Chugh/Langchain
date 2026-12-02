from pathlib import Path
import sys

base_path= Path(__file__).resolve().parents[2]
print(base_path)
if base_path not in sys.path:
    sys.path.insert(0,str(base_path))

from llm_client import get_llm
from langchain_core.prompts import ChatPromptTemplate
from utils.helpers import print_title, print_separator

def main():
    print_title("Chat Prompt Templete")
    llm=get_llm()
    chat_prompt= ChatPromptTemplate.from_messages(
        [
            ("system","You are an expert {profession}"),
            ("human","Explain {topic} in breif in less than {word_limit}"),
            ("ai","Sure! here is an explain of {topic}")
        ]
    )

    prompt=chat_prompt.invoke(
        {
            "profession":"SWE 2",
            "topic":"RAG and Vector DB and how are they related",
            "word_limit":200
        }
    )
    print (type(prompt))
    for message in prompt.messages:
        print(message.type.upper(),end=": ")
        print(message.content,"\n")

    print_separator()

    response= llm.invoke(prompt).text
    print(response)


if __name__ =="__main__":
    main()