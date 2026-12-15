import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import gradio as gr

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Set GEMINI_API_KEY in a .env file or environment variable.")

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = (
    "Explain concepts clearly and intuitively in under 100 words. "
    "The reader is an undergraduate Data Science and AI student with "
    "experience using Python for data cleaning, visualization, and modeling. "
    "Personalize naturally, without forced references."
)


def generate_explanation(input_text):
    if not input_text or not input_text.strip():
        return "Enter a concept to get an explanation."

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        contents=input_text.strip(),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            max_output_tokens=300,
            temperature=0.7,
        ),
    )
    return (response.text or "").strip()


demo = gr.Interface(
    fn=generate_explanation,
    inputs=gr.Textbox(label="Concept", lines=2, placeholder="e.g. gradient descent"),
    outputs=gr.Textbox(label="Explanation", lines=5),
    flagging_mode="never",
    title="Concept Explainer",
    description="Get a concise explanation tailored to your Data Science and AI background.",
)

if __name__ == "__main__":
    demo.launch()
