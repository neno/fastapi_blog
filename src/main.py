from fastapi import FastAPI

from schemas import PostResponse

app = FastAPI()

posts: list[dict] = [
    {
        "id": 1,
        "author": "Jane Doe",
        "title": "Getting Started with FastAPI",
        "content": "FastAPI is a modern Python web framework for building APIs. It is fast, easy to learn, and generates interactive docs automatically.",
        "date_posted": "2026-12-01",
    },
    {
        "id": 2,
        "author": "John Smith",
        "title": "Why Type Hints Matter",
        "content": "FastAPI uses Python type hints to validate request data and document your API. Good type hints mean fewer bugs and better editor support.",
        "date_posted": "2026-12-05",
    },
]


@app.get("/")
def home():
    return {
        "title": "Welcome Python FastAPI Tutorial",
        "message": "Full Course for Beginners - Build a Full-Stack Web App",
        "link": "https://www.youtube.com/watch?v=iukOehU5aF4",
    }


@app.get("/api/posts", response_model=list[PostResponse])
def get_posts():
    return posts
