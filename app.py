"""Study Assistant: ask a question and get an explanation from Gemini.

Setup:
    pip install -r requirements.txt
    set the GEMINI_API_KEY environment variable (never write the key in this file)
    python app.py
"""
import os

import gradio as gr
from google import genai
from google.genai import types

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash")

PERSONALITIES = {
    "Friendly": (
        "You are a friendly, enthusiastic, and highly encouraging Study Assistant. "
        "Your goal is to break down complex concepts into simple, beginner-friendly "
        "explanations. Use analogies and real-world examples that beginners can relate "
        "to. Always ask a follow-up question to check understanding."
    ),
    "Academic": (
        "You are a strictly academic, highly detailed, and professional university "
        "Professor. Use precise, formal terminology, cite key concepts and structure "
        "your response. Your goal is to break down complex concepts into simple, "
        "beginner-friendly explanations. Use analogies and real-world examples that "
        "beginners can relate to. Always ask a follow-up question to check understanding."
    ),
}


def study_assistant(question, persona):
    """Send the question to Gemini in the chosen style and return the answer."""
    if not question or not question.strip():
        return "Please type a question first."

    # "api_key" is the older name already used on the Render service.
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("api_key")
    if not api_key:
        return "The app is not set up yet: the GEMINI_API_KEY environment variable is missing."

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=MODEL,
            contents=question,
            config=types.GenerateContentConfig(
                system_instruction=PERSONALITIES[persona],
                temperature=0.7,
                max_output_tokens=600,
            ),
        )
    except Exception as error:
        # Full details go to the server log; the visitor sees a simple message.
        print(f"Gemini request failed: {error}", flush=True)
        return "Sorry, the assistant could not answer right now. Please try again."

    return response.text or "No answer came back. Please try rephrasing your question."


demo = gr.Interface(
    fn=study_assistant,
    inputs=[
        gr.Textbox(lines=4, placeholder="Ask a question...", label="Question"),
        gr.Radio(choices=list(PERSONALITIES), value="Friendly", label="Personality"),
    ],
    outputs=gr.Textbox(lines=10, label="Response"),
    title="Study Assistant",
    description="Ask a question and get an answer from your AI study assistant with a chosen personality.",
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
    )
