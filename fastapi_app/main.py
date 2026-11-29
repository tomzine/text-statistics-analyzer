from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from sqlalchemy.exc import SQLAlchemyError

import logging

from .logging_config import configure_logging

from .database import Base, engine
from . import models

from .routers.students import router as students_router
from .routers.classes import router as classes_router
from .routers.courses import router as courses_router
from .routers.auth import router as auth_router


# Create databse tables
Base.metadata.create_all(bind=engine)


#Create FastAPI application
app = FastAPI(
    title="Student Management API",
    description="A learning project using FastAPI and SQLAlchemy",
    version="1.0.0"
)


# confidure logger
configure_logging()
logger = logging.getLogger("chool_api.main")

# Create a centralized handler for sqlalchemyerror
@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(request: Request, exc: SQLAlchemyError):

    logger.error(
        "Database operation failed | Method: %s | Path: %s",
        request.method,
        request.url.path,
        exc_info=(type(exc), exc, exc.__traceback__)
    )
    
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )
# Register routers
app.include_router(students_router)
app.include_router(classes_router)
app.include_router(courses_router)
app.include_router(auth_router)