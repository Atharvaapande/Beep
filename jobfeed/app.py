from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI()


@app.get("/")
def get_all_jobs():
    return load()


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True,
):
    return search(
        city=city,
        role_contains=q, 
        fresher_only=fresher_only)