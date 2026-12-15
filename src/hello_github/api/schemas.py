"""Pydantic schemas for the API."""

from pydantic import BaseModel, Field


class GreetRequest(BaseModel):
    """Request body for POST /api/greet."""

    name: str = Field(default="World", min_length=1, max_length=100)


class GreetResponse(BaseModel):
    """Response body for greeting endpoints."""

    message: str
    name: str


class HealthResponse(BaseModel):
    """Response body for the health-check endpoint."""

    status: str
    version: str
