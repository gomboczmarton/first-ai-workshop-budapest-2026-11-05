"""The car-sharing API. Everything is under /api."""

from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Request
from fastapi.responses import JSONResponse

from app.db import database_url, make_engine, ping
from app.migrate import upgrade_to_head


def database_check(request: Request) -> Callable[[], bool]:
    return lambda: ping(request.app.state.engine)


router = APIRouter(prefix="/api")


@router.get("/health")
def health(check: Annotated[Callable[[], bool], Depends(database_check)]) -> JSONResponse:
    up = check()
    return JSONResponse(
        status_code=200 if up else 503,
        content={"status": "ok" if up else "down", "database": "up" if up else "down"},
    )


def create_app(run_migrations: bool = True) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        url = database_url()
        app.state.engine = make_engine(url)
        if run_migrations:
            upgrade_to_head(url)
        yield
        app.state.engine.dispose()

    app = FastAPI(title="Car sharing", lifespan=lifespan)
    app.include_router(router)
    return app


app = create_app()
