from openai import OpenAI
from dotenv import load_dotenv
import os 
from app.prompts import EXTRACT_JD_DETAILS
import json

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_jd(text: str) -> str:
    prompt = EXTRACT_JD_DETAILS.format(jd_text=text)
    try: 
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "user", "content": prompt}
            ],
        )
        print("\n Response from OpenAI: \n", response)
        return response.choices[0].message.content
    except Exception as e:
        return {"error": str(e)}
    



