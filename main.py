import requests
import os
from dotenv import load_dotenv
import json

load_dotenv()
API_KEY = os.getenv("API_KEY")
history = []

def send_to_ai(user_input):
    message = {"role": "user", "content": user_input}
    history.append(message)
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    data=json.dumps({
    "model": "openrouter/free",
    "messages": history,
    "reasoning": {"enabled": False}
    })
    try:
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            data=data
        )
        response.raise_for_status()
        data = response.json()
        answer = data["choices"][0]["message"]["content"]
        history.append({"role": "assistant", "content": answer})
        return answer
    except Exception as e:
        return f"ERROR: {type(e)}"


print("HINT: Type \"exit\" for ending conversation and type \"clear\" for clearing history.")
while True:
    user_input = input("USER: ")
    if user_input.lower()=="exit":
        print("END")
        break
    elif user_input.lower()=="clear":
        history = []
        print("History Cleared!")
    else:
        response = send_to_ai(user_input)
        print(response)

print("\n-----------------------------------------------------------\nhistroy: ", history)