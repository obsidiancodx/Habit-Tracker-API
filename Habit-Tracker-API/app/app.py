from fastapi import FastAPI
from app.routers import habits, users
from app.routers import habits, users
from fastapi import Request, Depends
from app.database import get_db
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Habit Tracker API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal server error"
        }
    )


app.include_router(
    habits.router,
    prefix="/habits",
    tags=["Habits"]
)

app.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)


# very first endpoint, checking status of app
@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "ok",
            "database": "connected"
        }
    except Exception:
        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "database": "unavailable"
            }
        )
    
# welcoming ! Also a checking endpoint
@app.get("/")
def welcome_user():
    return "Welcome here! Ready to track your Habits"
















