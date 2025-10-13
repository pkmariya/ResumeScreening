from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import CANDIDATE_EVALUATION_PROMPT
import json 

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def evaluate_candidate(candidate_details: str, jd_details: str) -> str:
    """
    Evaluate the candidate based on resume and job description analysis.
    
    Args:
        resume_analysis (dict): Analysis of the candidate's resume.
        jd_analysis (dict): Analysis of the job description.    

    """

    prompt = CANDIDATE_EVALUATION_PROMPT.format(resume_json =json.dumps(candidate_details), jd_json=json.dumps(jd_details))
    try:
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "user", "content": prompt}
            ],
        )
        print("\n Response from OpenAI: \n", response.choices[0].message.content)
        return response.choices[0].message.content
    except Exception as e:
        return {"error": str(e)}