import google.generativeai as genai
import ollama
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def generate_response(prompt):
    try:
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        # Fallback to Ollama
        result = ollama.chat(
            model="mistral",
            messages=[{"role": "user", "content": prompt}]
        )
        return result["message"]["content"]
