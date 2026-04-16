import requests

def generate_suggestions(text):

    prompt = f"""
You are an expert resume reviewer.

Analyze this resume and give improvement suggestions.

Resume:
{text}

Give:
- Skills improvement
- Missing sections
- Project suggestions
- Formatting tips

Use bullet points.
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()
        return result.get("response", "No suggestions generated.")

    except Exception as e:
        return f"⚠️ Ollama Error: {str(e)}"