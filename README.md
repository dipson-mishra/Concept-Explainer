# Concept Explainer

A small AI explainer that turns a concept into a concise, approachable explanation for an undergraduate studying Data Science and AI. The app uses a Gradio web interface and Google's official `google-genai` Python SDK to call the Gemini API.

## What it does

Enter a concept such as `gradient descent` and the app returns a short explanation. Its instructions ask Gemini to assume familiarity with Python data cleaning, visualization, and modeling, so it can connect ideas to a relevant learning background without forcing an analogy into every answer.

## How it works

1. Gradio collects a concept from a textbox.
2. `generate_explanation` trims the input and handles an empty submission.
3. The app sends the concept and a system instruction to Gemini's `generate_content` API.
4. The returned text is displayed in the Gradio output textbox.

Each call is a fresh request. The prompt supplies the learner's background and requested answer style, so Gemini does not depend on previous submissions.

## Setup

You need Python and a Gemini API key from [Google AI Studio](https://aistudio.google.com/). The key is read from `GEMINI_API_KEY`; `python-dotenv` also loads it from a local `.env` file.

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

Copy `.env.example` to `.env` and add your key:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
```

The app defaults to `gemini-3.5-flash-lite`. To use another Gemini model available to your API key, set `GEMINI_MODEL` in `.env`:

```dotenv
GEMINI_MODEL=gemini-3.5-flash-lite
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
├── agent.py          # Gradio concept explainer backed by Gemini
├── requirements.txt
├── README.md
├── .env.example      # Environment variable template
└── .gitignore
```

## Skills demonstrated

This project demonstrates applied AI engineering by turning an LLM into a focused, interactive learning tool. It explores prompt and context design, integration with Google's Gemini API through its official Python SDK, and LLM application development using Python and Gradio.

## Design decisions and tradeoffs

- **Gemini SDK:** The app uses `google-genai` and the Gemini `generate_content` API directly. This keeps the integration aligned with Google's current Python SDK and API surface.
- **Hosted inference:** There is no model download or local GPU requirement, so setup is lightweight. Each explanation depends on network access, a valid Gemini API key, model availability, and the API's usage limits and terms.
- **Stateless requests:** Each submission includes only the instruction and current concept. This keeps explanations independent, but follow-up questions cannot refer to earlier answers.
- **Short output budget:** The prompt asks for fewer than 100 words and the API call caps generation at 300 tokens. This encourages quick, readable answers, though the model may occasionally miss the requested length or omit useful nuance.
- **Gradio interface:** A compact Python interface keeps the project easy to run and change. It is intended as a local learning project rather than a hardened, multi-user production service.
- **API key checked at startup:** A missing `GEMINI_API_KEY` stops the app with a direct setup message instead of allowing the interface to start in a broken state.

## Current scope

This is a focused concept explainer: it does not train or fine-tune a model, retrieve sources, verify claims, or maintain chat history. Treat generated explanations as learning aids and check important details against course material or trusted references.
