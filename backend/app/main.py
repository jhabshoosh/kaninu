from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.data.seed import seed_chains_and_fees
from app.models.database import async_session, engine
from app.models.tables import Base  # noqa: F401 — registers all tables
from app.routers import health


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables (PoC — replace with Alembic migrations later)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Seed initial data
    async with async_session() as session:
        await seed_chains_and_fees(session)

    yield

    await engine.dispose()


app = FastAPI(
    title="Kaninu API",
    description="Digital Grocery Price Comparison for Israel",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
