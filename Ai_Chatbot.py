
from openai import OpenAI #pip install openAi
import os #pipn install os

client = OpenAI(api_key=os.getenv("sk-proj-VQsydctp1UMMeMFbMZAP1bJUI66vRDG-3nYTGzG-m81HHrK6CCe3KGrxCt1ZBpeD2QvLZF3nrrT3B1bkFJkD-sG_M_nKmQxx11PN2fcvfgvFeVb1PLz5C7j2HQRPyks6dasOxhGx2BxNH02PLIQWQTdmszUA"))

messages = []

def completion(user_message):
    messages.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages
    )

    assistant_reply = response.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })

    print(f"Jarvis: {assistant_reply}")

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Jarvis: Goodbye 👋")
            break
        completion(user_input)
