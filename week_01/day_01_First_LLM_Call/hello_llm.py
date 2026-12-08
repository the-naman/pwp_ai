import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key ka location batao")

client = Groq(api_key=my_api_key)

model = 'openai/gpt-oss-120b'
role = 'user'
prompt = input("Pucho kya puchna hai ? ")
# 'kumarnaman.com kiska website hai? tel me english'
# input("Pucho kya puchna hai ? ")


message = {
    'role': role,
    'content': prompt
}

messages = [message]

response = client.chat.completions.create(model=model, messages=messages)
print(response)

print()
print('*' * 121)
print()

answer = response.choices[0].message.content

print(answer)
