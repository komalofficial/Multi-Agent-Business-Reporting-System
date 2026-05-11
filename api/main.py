from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from pydantic import BaseModel
from workflows.reporting_graph import create_reporting_workflow
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Multi-Agent Business Reporting API")
workflow = create_reporting_workflow()

class ReportRequest(BaseModel):
    task: str

@app.get("/")
def read_root():
    return {"message": "Multi-Agent Business Reporting System is running"}

@app.post("/generate-report")
async def generate_report(request: ReportRequest):
    try:
        # For simplicity, we run it synchronously here. 
        # In a real production app, this would be a background task or handled via a queue.
        result = workflow.invoke({"task": request.task})
        return {
            "status": "success",
            "task": request.task,
            "analysis": result.get("analysis", {}),
            "insights": result.get("insights", []),
            "report_paths": result.get("report_paths", {})
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download-pdf")
def download_pdf():
    pdf_path = "reports/business_report.pdf"
    if os.path.exists(pdf_path):
        return FileResponse(pdf_path, media_type='application/pdf', filename="business_report.pdf")
    raise HTTPException(status_code=404, detail="PDF Report not found")

@app.get("/download-ppt")
def download_ppt():
    ppt_path = "reports/business_presentation.pptx"
    if os.path.exists(ppt_path):
        return FileResponse(ppt_path, media_type='application/vnd.openxmlformats-officedocument.presentationml.presentation', filename="business_presentation.pptx")
    raise HTTPException(status_code=404, detail="PPT Report not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
