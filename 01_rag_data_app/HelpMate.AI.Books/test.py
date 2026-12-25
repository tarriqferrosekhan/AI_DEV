import BooksRAG as br
from Utils import Utils
import os
import openai
from openai import OpenAI

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    #print("Current Working Directory:", os.getcwd())
    #print(os.path.dirname(os.path.abspath(__file__)))

    client = OpenAI()

    response = client.responses.create(
        model="gpt-4o",
        input="Capital of India",
    )
    print(response.output_text)

main()