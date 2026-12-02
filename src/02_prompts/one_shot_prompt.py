from pathlib import Path
import sys
base= Path(__file__).resolve().parents[2]

if(base not in sys.path):
    sys.path.insert(0,str(base))

from langchain_core.prompts import ChatPromptTemplate
from llm_client import get_llm
from utils.helpers import print_separator, print_title

def main():

    print_title("1 Shot Prompt")
    llm= get_llm()

    message= ChatPromptTemplate([
        ("system","You are an expert sentiment analysiis assistant"),
        ("human",""""
            Classify the sentiment as Positive, Negative, or Neutral.

            Example:

            Review: "The laptop is fast, lightweight, and has an amazing battery life."
            Sentiment: Positive

            Now classify the following review:

            Review: "{review}"
        """)],
    )

    message=message.invoke(
        {
            "review":"The phone looks premium, but its battery drains very quickly."
        }
    )
    # print(type(message))
    for m in message.messages:
        print_separator()
        # print (m)
        print(m.type.upper(), ": ", m.content, sep="")

    response = llm.invoke(message).text
    print_separator()
    print(response)

if __name__=="__main__":
    main()