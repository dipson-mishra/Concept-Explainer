# Concept Explainer

A small AI explainer that turns a concept into a concise, approachable explanation for an undergraduate studying Data Science and AI. The app uses a Gradio web interface and calls Groq's API directly through the official Groq Python SDK.

## What it does

Enter a concept such as `gradient descent` and the app returns an explanation under 100 words. Its instructions ask the model to assume familiarity with Python data cleaning, visualization, and modeling, so it can connect ideas to a relevant learning background without forcing an analogy into every answer.

## How it works

1. Gradio collects a concept from a textbox.
2. `generate_explanation` trims the input and handles an empty submission.
3. The app sends a system instruction and the concept to Groq's chat completions API.
4. The returned text is displayed in the Gradio output textbox.

The app uses the `openai/gpt-oss-20b` model through Groq. The prompt provides the learner's background and the requested answer style on each call, so the model receives the context needed for a concise explanation without relying on a previous conversation.

## Setup

You need Python and a Groq API key. The key is read from the `GROQ_API_KEY` environment variable; `python-dotenv` also loads it from a local `.env` file.

Create and activate a virtual environment, then install the app dependencies:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the project folder:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Keep `.env` private and out of version control. Do not paste an API key into source code or a public issue.

## Run

```bash
python agent.py
```

Gradio prints a local URL in the terminal. Open it in a browser, enter a concept, and submit. Stop the server with `Ctrl+C`.

## Project structure

```text
.
├── agent.py       # Gradio concept explainer backed by Groq
├── requirements.txt
├── README.md
└── .gitignore
```

## Skills demonstrated

This project demonstrates **applied AI engineering** by turning an LLM into a focused, interactive learning tool. It explores **prompt and context engineering** to guide explanations for a specific audience, **third-party API integration** with Groq, and **LLM application development** using Python and Gradio.

## Design decisions and tradeoffs

- **Groq's SDK instead of ChatOpenAI:** The app uses `groq.Groq` directly. This avoids an extra client abstraction and sends requests to the provider the project is configured to use. It does mean the app is coupled to Groq's SDK and API shape.
- **Hosted inference instead of a local model:** There is no model download or local GPU requirement, so setup is lightweight. Each explanation depends on network access, a valid Groq API key, and the model being available to the account. API usage is subject to Groq's current limits and terms.
- **Stateless requests:** Each submission is sent as a fresh request with the instruction and current concept only. This keeps explanations independent and avoids retaining conversation history, but follow-up questions cannot refer to earlier answers.
- **Short output budget:** The prompt asks for fewer than 100 words and the API call caps generation at 300 tokens. This encourages quick, readable answers, though the model may occasionally miss the requested length or omit useful nuance.
- **Gradio for the interface:** A compact Python interface keeps the project easy to run and change. It is intended as a local learning project rather than a hardened, multi-user production service.
- **API key checked at startup:** A missing `GROQ_API_KEY` stops the app with a direct setup message instead of allowing the interface to start in a broken state.

## Current scope

This is a focused concept explainer: it does not train or fine-tune a model, retrieve sources, verify claims, or maintain chat history. Treat generated explanations as learning aids and check important details against course material or trusted references.
