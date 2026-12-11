from dotenv import load_dotenv
import os

import gradio as gr
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("Set GROQ_API_KEY in a .env file or environment variable.")

client = Groq(api_key=api_key)


def generate_explanation(input_text):
    if not input_text or not input_text.strip():
        return "Enter a concept to get an explanation."
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "Explain concepts clearly and intuitively in under 100 words. "
                "The reader is an undergraduate Data Science and AI student with "
                "experience using Python for data cleaning, visualization, and modeling. "
                "Personalize naturally, without forced references.",
            },
            {"role": "user", "content": input_text.strip()},
        ],
        max_tokens=300,
        temperature=0.7,
    )
    return response.choices[0].message.content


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

