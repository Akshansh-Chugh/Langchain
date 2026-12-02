from pathlib import Path
import sys
import os
from dotenv import load_dotenv
load_dotenv()
project_root = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(project_root))

from langchain_openai import ChatOpenAI

from utils.helpers import print_title ,print_separator

def main():
    print_title("LM studio test")

    llm=get_llm

    print("Enter quit to stop")

    # prompt= "Write a 100 word essay on generative AI"
    # result=llm.invoke(prompt)
    # content= result.content
    # print("AI: ",content, flush=True)

    while(True):
        prompt= input("You: ")
        if prompt in ["quit","exit"]:
            print("GoodBye")
            print_separator()
            break
        result=llm.invoke([("system", "Respond directly. Do not include internal thoughts or <think> tags."),("user", prompt)]).content
        print("AI: ",result.strip(),"\n\n", sep="")
    
if(__name__=="__main__"):
    main()