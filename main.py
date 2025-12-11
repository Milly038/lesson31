from fastapi import FastAPI
from routers import authors, books, api_key
from database import create_database

app = FastAPI(
    title="Book Management System",
    description="An API for managing authors, books, and genres",
    version="1.0.0",
)



app.include_router(api_key.router, prefix="/validate_key", tags=["API Keys"])
app.include_router(authors.router, prefix="/authors", tags=["Authors"])
app.include_router(books.router, prefix="/books", tags=["Books"])

@app.on_event("startup")
def startup():
    create_database()
