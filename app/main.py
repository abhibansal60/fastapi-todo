from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database.connection import engine
from .models.todo import Base
from .api.todos import router as todos_router

app = FastAPI(
    title="FastAPI Todo List",
    description="A simple todo list API built with FastAPI",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev server default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    Base.metadata.create_all(bind=engine)


app.include_router(todos_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI Todo List API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
