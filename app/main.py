from fastapi import FastAPI
import uvicorn

# Try relative import first, fallback to absolute
try:
    from .routes import router
except ImportError:
    from app.routes import router

app = FastAPI(
    title="PFC - Personal Finance Companion API",
    description="An API for analyzing personal finance-related text using IBM Watsonx NLU.",
    version="0.1.0",
)

# Register routes
app.include_router(router)

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to the PFC API! Visit /docs for API documentation."}


# 👇 Run with either `python -m app.main` or `python app/main.py`
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
