from fastapi import APIRouter

from app.github.client import create_issue, get_repos
from app.github.schemas import IssueCreate

router = APIRouter()


@router.get(
    "/repos/{username}",
    summary="Fetch user repositories",
    description="Fetch all public repositories for a given GitHub username.",
)
def fetch_repos(username: str):
    return get_repos(username)


@router.post(
    "/create-issue",
    summary="Create a new issue",
    description="Create a new issue in a specified repository.",
)
def create_new_issue(issue: IssueCreate):
    return create_issue(issue.owner, issue.repo, issue.title, issue.body)
