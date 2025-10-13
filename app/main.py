from fastapi import FastAPI, UploadFile
from fastapi.responses import JSONResponse
from app.parsepdf import parse_pdf
# from app.agents.resume_extraction import extract_resume_data    
import json
from app.agents.resume_extraction import analyze_resume
# from app.agents.jd_extraction import extract_jd_data
from app.agents.jd_extraction import analyze_jd
from app.agents.candidate_evaluation import evaluate_candidate

app = FastAPI()

@app.post("/screening/")
async def screen_resume(resume: UploadFile):
    resume_text = parse_pdf(resume.file)
    # resume_details_extracted = extract_resume_data(resume_text)

    resume_text = parse_pdf(resume.file)
    candidate_details = analyze_resume(resume_text)

    jd_text = ""
    with open("ui/resources/Mariya_CV.pdf", "rb") as file:
        jd_text = parse_pdf(file)

    jd_details = analyze_jd(jd_text)

    evaluation = evaluate_candidate(candidate_details, jd_details)
    print("\n Evaluation result: \n", evaluation)

    result_json = json.loads(evaluation)
    return JSONResponse(content=result_json)