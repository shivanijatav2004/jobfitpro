from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import fitz  # PyMuPDF

app = FastAPI()

# ✅ CORS FIX (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ SKILLS LIST
skills_db = ["java","python","c","c++","javascript","html","css","react","node.js","spring boot","sql","mysql","mongodb""api""rest api","git","github","machine learning", "artificial intelligence","data structures","algorithms","oop","operating system""computer networks","problem solving","communication","teamwork"]

@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    try:
        # 📄 PDF read
        content = ""
        pdf = fitz.open(stream=await file.read(), filetype="pdf")

        for page in pdf:
            content += page.get_text()

        content = content.lower()

        # 🎯 Skill match
        found = [skill for skill in skills_db if skill in content]
        missing = [skill for skill in skills_db if skill not in found]

        score = int((len(found) / len(skills_db)) * 100)

        return {
            "score": score,
            "skills_found": found,
            "missing_skills": missing,
            "matched": len(found),
            "total": len(skills_db),
            "breakdown": {
                "technical": 90,
                "experience": 80,
                "education": 85,
                "soft": 75
            }
        }

    except Exception as e:
        return {"error": str(e)}