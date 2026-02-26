from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, tasks
from app.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Management API",
    description="""
    A RESTful API for managing tasks with user authentication.
    
    ## Features
    
    * **User Authentication** - Register, login, and JWT-based authentication
    * **Task Management** - Full CRUD operations for tasks
    * **User Isolation** - Users can only access their own tasks
    * **Pagination** - Paginated task listing with filtering
    
    ## Authentication
    
    1. Register a new account using `/auth/register`
    2. Login using `/auth/login` to get a JWT token
    3. Include the token in the `Authorization` header: `Bearer <token>`
    """,
    version="1.0.0",
    contact={
        "name": "API Support",
    },
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/", tags=["Root"])
def root():
    """API health check endpoint."""
    return {
        "message": "Task Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["Root"])
def health_check():
    """Health check endpoint for monitoring."""
    return {"status": "healthy"}
