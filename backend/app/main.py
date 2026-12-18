from fastapi import FastAPI
from app.api.v1.endpoints import auth, cost
from app.db.database import engine, Base

app = FastAPI(title="Project Template")

app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(cost.router, prefix="/api/v1/cost", tags=["cost"])

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all) # Optional: drops tables on startup
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
def read_root():
    return {"message": "Server is running"}
