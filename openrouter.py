import os
import requests
import json

from dotenv import load_dotenv

load_dotenv()

def get_reply(prompt):

    api_key = os.getenv("OPENROUTER_API_KEY")

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "openrouter/free",
            "messages": [
            {
                "role": "user",
                "content": prompt
            }
            ],
            "temperature": 0
        })
    )

    data = response.json()

    return data["choices"][0]["message"]["content"]

    # print(response.json())