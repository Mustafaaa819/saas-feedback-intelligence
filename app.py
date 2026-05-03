import traceback
import logging
from fastapi import FastAPI, UploadFile, File, Request, Form       # pyright: ignore[reportMissingImports]
from fastapi.responses import HTMLResponse, JSONResponse      # pyright: ignore[reportMissingImports]
from fastapi.templating import Jinja2Templates       # pyright: ignore[reportMissingImports]
import uvicorn      # pyright: ignore[reportMissingImports]

logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

from core.batch_processor import process_csv
from core.analytics_engine import generate_analytics
from core.report_generator import generate_report

app = FastAPI(title="SaaS Feedback Intelligence")
templates = Jinja2Templates(directory="templates")

#Storing latest results in memory
latest_results = {}

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
    request=request, 
    name="index.html", 
    context={} # You can add other variables here
)


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    try:
        contents = await file.read()

        results = process_csv(contents)
        analytics = generate_analytics(results)
        report = generate_report(results, analytics)

        latest_results["results"] = results
        latest_results["analytics"] = analytics
        latest_results["report"] = report

        return JSONResponse({
            "status": "success",
            "analytics": analytics,
            "results": results,
            "report": report
        })
    except Exception as e:
        logger.error("Analysis pipeline failed:\n%s", traceback.format_exc())
        return JSONResponse(
            {"status": "error", "detail": str(e)},
            status_code=500
        )


@app.get("/results", response_class=HTMLResponse)
async def results_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="results.html",
        context={
            "analytics": latest_results.get("analytics", {}),
            "results": latest_results.get("results", []),
            "report": latest_results.get("report", "")
        }
    )



if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)