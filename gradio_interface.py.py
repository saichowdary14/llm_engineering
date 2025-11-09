import os
from IPython.display import Markdown,display
from openai import OpenAI
import gradio as gr






# ================================================================
# Program Title: Simple Word Capitalizer using Gradio Interface
# Description: This program takes a word as input and returns its
#              capitalized form using a Gradio textbox interface.
# ================================================================

def capital(word):
    print(f"this capitalize the  given word : {word} ")
    return word.upper()

# gr.Interface(fn=capital,inputs="textbox",outputs="textbox",flagging_mode="never").launch()











# ================================================================
# Program Title: Basic Chatbot using Ollama API
# Description: A simple chatbot function that generates a single
#              response for a given user prompt using a local model.
# ================================================================
OLLAMA_BASE_URL="http://localhost:11434/v1"
ollama=OpenAI(base_url=OLLAMA_BASE_URL,api_key="ollama")


def chat_bot(prompt):
    messages=[{"role":"system","content":"you are an useful and police assistent who wrote the discriptions for given task"},
              {"role":"user","content":prompt}]
    response=ollama.chat.completions.create(model="qwen2.5:1.5b",messages=messages)
    return response.choices[0].message.content

# gr.Interface(fn=chat_bot,inputs="textbox",outputs="textbox",flagging_mode="never").launch()













# ================================================================
# Program Title: Streaming Chatbot with Model Selection
# Description: A Gradio-based chatbot that supports live streaming
#              responses and allows users to select between multiple
#              models for generating replies.
# ================================================================

def stream_bot(prompt,model):
    messages=[{"role":"system","content":"you are an useful and police assistent who wrote the discriptions for given task"}]+[{"role":"user","content":prompt}]
    response=ollama.chat.completions.create(model=model,messages=messages,stream=True)
    result=""
    for chunk in response:
        result+=chunk.choices[0].delta.content or ""    
        yield result
  


message_input=gr.Textbox(label="your message",info="this is llama chat bot ",lines=10)
model_selector=gr.Dropdown(["qwen2.5:1.5b", "llama3.2:1b"],label="select_model",value="qwen2.5:1.5b")
message_output=gr.Markdown(label="response")
view=gr.Interface(fn=stream_bot,
                  inputs=[message_input,model_selector],
                  outputs=[message_output],
                  title="chatbot",
                   examples=[
        ["Explain the Transformer architecture to a layperson","qwen2.5:1.5b"],
        ["Explain the Transformer architecture to an aspiring AI engineer","llama3.2:1b"]],
        flagging_mode="never"
        )
# view.launch()











# ================================================================
# Program Title: Basic Chatbot using Ollama API
# Description: A simple chatbot function that generates a single
#              response for a given user prompt using a local model.
# ================================================================

def chat(message, history):
    history = [{"role":h["role"], "content":h["content"]} for h in history]
    messages = [{"role": "system", "content": "your an helpful assistent"}] + history + [{"role": "user", "content": message}]
    stream = ollama.chat.completions.create(model="qwen2.5:1.5b", messages=messages, stream=True)
    response = ""
    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        yield response

gr.ChatInterface(fn=chat, type="messages").launch()
