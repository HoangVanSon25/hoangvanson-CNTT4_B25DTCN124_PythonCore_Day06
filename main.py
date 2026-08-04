from fastapi import FastAPI
from endpoint.books import router
app = FastAPI()
app.include_router(router)
