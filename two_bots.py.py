import os
from openai import OpenAI
import requests
from IPython.display import Markdown,display

OLLAMA_BASE_URL="http://localhost:11434/v1"
ollama=OpenAI(base_url=OLLAMA_BASE_URL,api_key="ollama")
qwen_model="qwen2.5:1.5b"
llama_model="llama3.2:1b"
# gemma_model="gemma:2b"
llama_system_msg=""" your  very polite and give the answers in very good manner"""
qwen_system_msg="""your very rude what ever msg given behave rude """
llama_msg=["hi"]
qwen_msg=["hello"]


def call_llama():
    messages=[{"role":"system","content":llama_system_msg}]
    for qwen,llama in zip(qwen_msg,llama_msg):
        messages.append({"role":"assistant","content":llama})
        messages.append({"role":"user","content":qwen})
    response=ollama.chat.completions.create(model=llama_model,messages=messages)
    result=response.choices[0].message.content
    return result

def call_qwen():
    messages=[{"role":"system","content":qwen_system_msg}]
    for qwen,llama in zip(qwen_msg,llama_msg):
        messages.append({"role":"user","content":llama})
        messages.append({"role":"assistant","content":qwen})
    messages.append({"role":"user","content":llama[-1]})
    response=ollama.chat.completions.create(model=qwen_model,messages=messages)
    result=response.choices[0].message.content
    return result




# Initial messages
print(f"\n### LLAMA:\n{llama_msg[0]}\n")
print(f"### QWEN:\n{qwen_msg[0]}\n")

# Conversation loop
for i in range(3):
    llama_next = call_llama()
    print(f"\n### LLAMA:\n{llama_next}\n")
    llama_msg.append(llama_next)

    qwen_next = call_qwen()
    print(f"\n### QWEN:\n{qwen_next}\n")
    qwen_msg.append(qwen_next)

# display(Markdown(f"### LLAMA:\n {llama_msg[0]}\n"))
# display(Markdown(f"### QWEN: \n {qwen_msg[0]}\n"))
# for i in range(3):
#     llama_next=call_llama()
#     display(Markdown(f"### LLAMA:\n{(llama_next)}\n"))
#     llama_msg.append(llama_next)
#     qwen_next=call_qwen()
#     display(Markdown(f"### QWEN : \n{qwen_next}\n"))
#     qwen_msg.append(qwen_next)

