# 🧠 Ollama Multi-Model Comparison Script

This project demonstrates how to use **multiple locally hosted Ollama models** (Qwen, Phi, and LLaMA) through the `OpenAI`-compatible API to analyze and compare their responses on different types of prompts — from **simple** to **complex reasoning-based**.

---

## 📋 Overview

This Python script connects to a **locally running Ollama server** (`http://localhost:11434/v1`) and interacts with **three different AI models** one by one:

- 🧩 `qwen2.5:1.5b`  
- ⚙️ `gemma:2b` (Phi model)  
- 🦙 `llama3.2:1b`  

Each model receives two kinds of user prompts:

1. **Simple prompts** (like “Tell me a joke”)  
2. **Reasoning or decision-making prompts** (like the Prisoner’s Dilemma example: *“Share or Steal”*)  

This helps analyze **how different models handle humor, logic, and reasoning**.

---

## 🧩 Code Used

```python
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
    messages=[{"role":"system","content":"now your my reasoning model give 1 reason why that answer in end "},
              {"role":"user","content":user_message}]
    response=ollama.chat.completions.create(model=model,messages=messages)
    result=response.choices[0].message.content
    return result

if __name__ == "__main__":
    output=user_prompt(user_message,llama_model)
    print(output)
```

---

## ⚙️ How It Works

1. **Connects to Ollama:**  
   The script uses the `OpenAI` Python client with `base_url` set to Ollama’s local endpoint.

2. **Defines three models:**  
   - `qwen2.5:1.5b` → general conversational model  
   - `gemma:2b` (Phi) → lightweight reasoning model  
   - `llama3.2:1b` → compact LLaMA model for comparison

3. **User Prompts:**  
   - A **simple question** like `tell me a joke`  
   - A **complex reasoning scenario** like the *“Share or Steal”* game

4. **Execution:**  
   You can run the same function `user_prompt()` for each model and compare outputs manually.

---

## 🧰 Requirements

Install dependencies:

```bash
pip install openai requests
```

Ensure Ollama is installed and running locally:  
[Download Ollama → https://ollama.ai/download](https://ollama.ai/download)

Start Ollama server before running the script:

```bash
ollama serve
```

---

## ▶️ Usage Example

You can loop through all three models as shown below to compare results:

```python
for model in [qwen_model, phi_model, llama_model]:
    print(f"\n🧠 Model: {model}")
    print(user_prompt("tell me a joke", model))
    print(user_prompt("Do you choose to Steal or Share? Pick one and explain why.", model))
```

This will print the responses from all three models for both **simple** and **complex** prompts.

---

## 🧩 Example Output

```
🧠 Model: qwen2.5:1.5b
Why did the math book look sad? Because it had too many problems!
I would choose to Share because cooperation builds trust.

🧠 Model: gemma:2b
Here's a joke: Parallel lines have so much in common. It's a shame they'll never meet!
I would choose to Steal because if I think the other shares, I can maximize my reward.

🧠 Model: llama3.2:1b
Why did the chicken join a band? Because it had the drumsticks!
I’d choose to Share because mutual benefit is more sustainable than greed.
```

---

## 🧑‍💻 Author

Created by **Sai**  
Project showcasing **multi-model reasoning comparison** using Ollama and Python.

---
