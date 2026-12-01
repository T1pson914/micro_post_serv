from contextlib import asynccontextmanager
from fastapi import FastAPI
from core import engine



@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        yield
    finally:
        await engine.dispose()



app = FastAPI(lifespan=lifespan)
