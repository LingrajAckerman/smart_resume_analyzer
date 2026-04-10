from fastapi import FastAPI, HTTPException, UploadFile, File

app = FastAPI()

@app.post("/analyze-resume")
def analyze_resume(file : UploadFile = File(...)):
    if not (file.filename.endswith(".pdf") or file.filename.endswith(".txt")):
        raise HTTPException(status_code=400, detail="only pdf and txt files are allowed")