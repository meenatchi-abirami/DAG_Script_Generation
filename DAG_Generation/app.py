from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import generate, validate, examples

app = FastAPI(title="DAG Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate.router, prefix="/generate", tags=["generate"])
app.include_router(validate.router, prefix="/validate", tags=["validate"])
app.include_router(examples.router, prefix="/examples", tags=["examples"])

@app.get("/healthz")
def healthz():
    return {"status": "ok"}
