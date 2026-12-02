from llm_client import get_llm
from utils.helpers import print_title, print_separator


def main():

    print_title("LangChain Chatbot Test")
    llm = get_llm()
    print(f"LLM Loaded Successfully: {llm.__class__.__name__}")
    print_separator()
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("\nGoodbye!")
            break
        
        response = llm.invoke(user_input)
        # print("RAW RESPONSE:", repr(response))
        # print("CONTENT TYPE:", type(response.content))
        text = response.content[0]["text"] if isinstance(response.content, list) else response.content
        print(f"\nAI: {text}\n", flush=True)

if __name__ == "__main__":
    main()