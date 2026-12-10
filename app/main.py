from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from app.demo_routes import router
from app.capture_routes import router as captures
from app.identity_routes import router as identity
app=FastAPI(title="Guinea Address 360",version="0.2.0")
app.include_router(router)
app.include_router(captures)
app.include_router(identity)
root=Path(__file__).resolve().parents[1]
for folder in ("web","field","citizen","landing"):
    app.mount("/"+folder,StaticFiles(directory=root/folder),name=folder)
@app.get("/")
def home():
    return RedirectResponse("/web/hub.html")
@app.get("/healthz")
def health():
    return {"status":"ok"}
