from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.utils.db import Base, engine
from src.users.router import user_route
from src.prompt.router import prompt_route
from src.projects.router import project_route

Base.metadata.create_all(engine)

app = FastAPI(title="Document Summarizer Agent")

# CORS configuration
origins = [
    "http://localhost:5173",
    "https://ui-prompt-manager-b4zf.vercel.app",
    "https://ui-prompt-manager.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=r"https://ui-prompt-manager-b4zf(?:-[a-z0-9]+)?\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_route)
app.include_router(prompt_route)
app.include_router(project_route)
