from openai import OpenAI
import json
import os
from dotenv import load_dotenv
from app.prompts import EXTRACT_CANDIDATE_DETAILS

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_resume(text: str) -> str:
    prompt = EXTRACT_CANDIDATE_DETAILS.format(resume_text=text)
 
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    content = response.choices[0].message.content
    try:
        # Try to parse as JSON first
        parsed = json.loads(content)
        return parsed
    except json.JSONDecodeError:
        # If not valid JSON, wrap the raw text in a dict
        return {"extracted_text": content}

