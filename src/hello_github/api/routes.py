"""API routes."""

from fastapi import APIRouter, HTTPException

from .. import __version__
from ..core import greet
from .schemas import GreetResponse, HealthResponse, GreetRequest

router = APIRouter(prefix="/api")


@router.get("/health", response_model=HealthResponse, tags=["meta"])
def health() -> HealthResponse:
    """Liveness probe with version info."""
    return HealthResponse(status="ok", version=__version__)


@router.get("/greet", response_model=GreetResponse, tags=["greet"])
def greet_get(name: str = "World") -> GreetResponse:
    """Greet via query string: ``GET /api/greet?name=Alice``."""
    try:
        message = greet(name)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return GreetResponse(message=message, name=name)


@router.post("/greet", response_model=GreetResponse, tags=["greet"])
def greet_post(payload: GreetRequest) -> GreetResponse:
    """Greet via JSON body: ``POST /api/greet`` with ``{"name": "Alice"}``."""
    message = greet(payload.name)
    return GreetResponse(message=message, name=payload.name)
