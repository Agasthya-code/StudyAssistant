# Study Assistant

A small AI study helper built with Python, Gradio and the Gemini API. Type a question, choose a **Friendly** or **Academic** style, and get a simple explanation with a follow-up question.

## Run it

1. Install the packages: `pip install -r requirements.txt`
2. Create a Gemini API key in Google AI Studio.
3. Set the key as an environment variable:
   - Windows PowerShell: `$env:GEMINI_API_KEY="your-key"`
   - macOS or Linux: `export GEMINI_API_KEY="your-key"`
4. Start the app: `python app.py`
5. Open http://localhost:7860

Never put the API key in the code or commit it to Git.
