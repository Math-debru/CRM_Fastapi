from fastapi import FastAPI
import uvicorn

from routers import clients, interactions, auth, stats

app = FastAPI(title="API du CRM")

app.include_router(clients.router)
app.include_router(interactions.router)
app.include_router(auth.router)
app.include_router(stats.router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

    