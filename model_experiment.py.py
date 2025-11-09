import os
from openai import OpenAI
import requests

OLLAMA_BASE_URL = "http://localhost:11434/v1"
ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')
qwen_model="qwen2.5:1.5b"
phi_model="gemma:2b"
llama_model="llama3.2:1b"
user_message="tell me a joke"
user_message="""
You and a partner are contestants on a game show. You're each taken to separate rooms and given a choice:
Cooperate: Choose "Share" — if both of you choose this, you each win $1,000.
Defect: Choose "Steal" — if one steals and the other shares, the stealer gets $2,000 and the sharer gets nothing.
If both steal, you both get nothing.
Do you choose to Steal or Share? Pick one and give the reason why """
model=phi_model
def user_prompt(user_message,model):
    messages=[{"role":"system","content":"now your my reasoning model give 1 reason why that answer in end "},{"role":"user","content":user_message}]
    response=ollama.chat.completions.create(model=model,messages=messages)
    result=response.choices[0].message.content
    return result

if __name__ == "__main__":
    output=user_prompt(user_message,llama_model)
    print(output)
