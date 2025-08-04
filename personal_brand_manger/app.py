from fastapi import FastAPI
from contextlib import asynccontextmanager
import uvicorn
from schedular.weekly_task import schedule_weekly_task

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    schedule_weekly_task()
    yield
    # Shutdown
    pass

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"status": "Personal Brand Manager is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)