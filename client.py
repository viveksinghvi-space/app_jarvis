from openai import OpenAI

client = OpenAI(
    api_key= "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"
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