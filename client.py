from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()


client = OpenAI(
    api_key=os.getenv("api_key")
)

completion =  client.chat.completions.create(
    model= "gpt-4",
    messages= [
        { "role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google cloud" },
        {
            "role": "user",
            "content": "Who is shahruk khan",
        },
    ],
)

print(completion.choices[0].message.content)