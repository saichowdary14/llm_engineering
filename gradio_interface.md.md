# 🧰 Multi-Feature Ollama & Gradio Demo

This project combines **four independent Python programs** that demonstrate various capabilities — from simple word manipulation to interactive AI chatbots using **Ollama models** and **Gradio interfaces**.

Each section of the file is modular and self-contained, showcasing the progression from basic text processing to advanced AI chat interactions.

---

## 📘 Overview

| Section | Title | Description |
|----------|--------|-------------|
| 1 | Simple Word Capitalizer | Capitalizes a given input word using Gradio interface |
| 2 | Basic Chatbot (Ollama API) | A single-turn chatbot using Qwen model locally |
| 3 | Streaming Chatbot with Model Selection | A Gradio chatbot with real-time streaming and model choice |
| 4 | Memory-Based Chat Interface | A conversational chatbot that remembers chat history |

---

## ⚙️ Requirements

Install all dependencies using:

```bash
pip install openai gradio ipython requests
```

You also need **Ollama** installed and running locally.

👉 [Download Ollama](https://ollama.ai/download)

Start Ollama before running any chatbot code:

```bash
ollama serve
```

---

## 1️⃣ Simple Word Capitalizer

**Program Title:** `Simple Word Capitalizer using Gradio Interface`  
**Description:** Takes a word as input and returns its capitalized version.

### Code Summary:
```python
def capital(word):
    print(f"this capitalize the given word : {word}")
    return word.upper()
```

You can launch the Gradio UI by uncommenting the line:

```python
gr.Interface(fn=capital, inputs="textbox", outputs="textbox", flagging_mode="never").launch()
```

### Example:
Input → `hello`  
Output → `HELLO`

---

## 2️⃣ Basic Chatbot using Ollama API

**Program Title:** `Basic Chatbot using Ollama API`  
**Description:** Generates a single response from a **local Qwen model** for a user-provided prompt.

### Code Summary:
```python
def chat_bot(prompt):
    messages=[{"role":"system","content":"you are a useful and polite assistant who writes descriptions for given tasks"},
              {"role":"user","content":prompt}]
    response=ollama.chat.completions.create(model="qwen2.5:1.5b",messages=messages)
    return response.choices[0].message.content
```

To launch this chatbot via Gradio, uncomment:
```python
gr.Interface(fn=chat_bot, inputs="textbox", outputs="textbox", flagging_mode="never").launch()
```

### Example:
Input → `Write a description for a data cleaning task.`  
Output → *(Qwen model-generated explanation)*

---

## 3️⃣ Streaming Chatbot with Model Selection

**Program Title:** `Streaming Chatbot with Model Selection`  
**Description:** Interactive chatbot that streams responses live and lets users choose between **Qwen** and **LLaMA** models.

### Code Summary:
```python
def stream_bot(prompt, model):
    messages=[{"role":"system","content":"you are a useful and polite assistant who writes descriptions for given tasks"},
              {"role":"user","content":prompt}]
    response=ollama.chat.completions.create(model=model, messages=messages, stream=True)
    result = ""
    for chunk in response:
        result += chunk.choices[0].delta.content or ""    
        yield result
```

The Gradio interface includes a dropdown for model selection and examples for testing.

### Example Launch:
```python
view.launch()
```

### UI Components:
- **Textbox** → user input  
- **Dropdown** → select model (`qwen2.5:1.5b` or `llama3.2:1b`)  
- **Markdown** → shows streamed output  

### Example Prompts:
| Prompt | Model |
|---------|--------|
| Explain the Transformer architecture to a layperson | Qwen |
| Explain the Transformer architecture to an aspiring AI engineer | LLaMA |

---

## 4️⃣ Memory-Based Chat Interface

**Program Title:** `Basic Chatbot using Ollama API (Memory Version)`  
**Description:** A persistent chat interface that remembers previous messages, powered by **Gradio ChatInterface**.

### Code Summary:
```python
def chat(message, history):
    history = [{"role":h["role"], "content":h["content"]} for h in history]
    messages = [{"role": "system", "content": "you are a helpful assistant"}] + history + [{"role": "user", "content": message}]
    stream = ollama.chat.completions.create(model="qwen2.5:1.5b", messages=messages, stream=True)
    response = ""
    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        yield response

gr.ChatInterface(fn=chat, type="messages").launch()
```

This section enables **continuous chat memory**, similar to how modern chatbots hold conversation context.

---

## 💬 Summary of Features

✅ Word Capitalization (Beginner Example)  
✅ Simple Chatbot (One-shot Responses)  
✅ Real-time Streaming Chat with Model Switcher  
✅ Persistent Chat Memory with Context Retention  

---

## 🧑‍💻 Author

Created by **Sai**  
This script acts as a **comprehensive demo** for building Gradio + Ollama-powered AI chat applications ranging from simple tools to dynamic assistants.

---
