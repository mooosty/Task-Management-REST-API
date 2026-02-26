# Task Management API

A RESTful API for managing tasks with user authentication built with FastAPI and MySQL.

## Features

- **User Authentication**
  - User registration with email validation
  - Secure login with JWT tokens
  - Password hashing using bcrypt

- **Task Management (CRUD)**
  - Create, read, update, and delete tasks
  - Task properties: title, description, due date, status
  - User isolation - users can only access their own tasks

- **Additional Features**
  - Pagination for task listing
  - Input validation using Pydantic
  - Automatic API documentation (Swagger/OpenAPI)
  - Docker support for easy deployment

## Tech Stack

- **Framework**: FastAPI (Python 3.11)
- **Database**: MySQL 8.0
- **ORM**: SQLAlchemy
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt (passlib)
- **Containerization**: Docker & Docker Compose

## Project Structure

```
task-manager/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection setup
│   ├── models/              # SQLAlchemy ORM models
│   │   ├── user.py
│   │   └── task.py
│   ├── schemas/             # Pydantic request/response schemas
│   │   ├── user.py
│   │   └── task.py
│   ├── routers/             # API route handlers
│   │   ├── auth.py
│   │   └── tasks.py
│   └── utils/               # Utility functions
│       ├── auth.py          # JWT & password utilities
│       └── dependencies.py  # FastAPI dependencies
├── migrations/
│   └── init.sql             # Database initialization script
├── docker-compose.yml       # Docker Compose configuration
├── Dockerfile               # Docker image definition
├── requirements.txt         # Python dependencies
├── postman_collection.json  # Postman API collection
└── README.md
```

## Setup Instructions

### Prerequisites

- Docker and Docker Compose installed
- (Optional) Python 3.11+ for local development

### Quick Start with Docker

1. **Clone the repository**
   ```bash
   cd "task manager"
   ```

2. **Start the application**
   ```bash
   docker-compose up --build
   ```

3. **Access the API**
   - API: http://localhost:8000
   - Swagger Documentation: http://localhost:8000/docs
   - ReDoc Documentation: http://localhost:8000/redoc

4. **Stop the application**
   ```bash
   docker-compose down
   ```

### Local Development (Without Docker)

1. **Install MySQL** and create a database named `task_manager`

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. **Initialize the database**
   ```bash
   mysql -u root -p task_manager < migrations/init.sql
   ```

6. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and get JWT token |
| GET | `/auth/me` | Get current user info |

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Get all tasks (paginated) |
| GET | `/tasks/{id}` | Get a specific task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## API Usage Examples

### 1. Register a User

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### 2. Login

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Create a Task

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "title": "Complete project",
    "description": "Finish the task management API",
    "due_date": "2026-03-01",
    "status": "pending"
  }'
```

### 4. Get All Tasks (with Pagination)

```bash
curl -X GET "http://localhost:8000/tasks?page=1&page_size=10" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 5. Update a Task

```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "status": "completed"
  }'
```

### 6. Delete a Task

```bash
curl -X DELETE http://localhost:8000/tasks/1 \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## Postman Collection

Import `postman_collection.json` into Postman to test all API endpoints.

**Usage:**
1. Open Postman
2. Click "Import" and select `postman_collection.json`
3. Run "Register User" to create an account
4. Run "Login" - the token is automatically saved
5. Test other endpoints (token is automatically included)

## Database Schema

### Users Table

| Column | Type | Description |
|--------|------|-------------|
| id | INT | Primary key, auto-increment |
| name | VARCHAR(100) | User's full name |
| email | VARCHAR(255) | Unique email address |
| hashed_password | VARCHAR(255) | Bcrypt hashed password |
| created_at | TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP | Last update timestamp |

### Tasks Table

| Column | Type | Description |
|--------|------|-------------|
| id | INT | Primary key, auto-increment |
| title | VARCHAR(200) | Task title |
| description | TEXT | Task description |
| due_date | DATE | Task due date |
| status | ENUM | 'pending' or 'completed' |
| user_id | INT | Foreign key to users |
| created_at | TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP | Last update timestamp |

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | MySQL connection string | mysql+pymysql://taskuser:taskpassword@localhost:3306/task_manager |
| SECRET_KEY | JWT signing key | (change in production!) |
| ALGORITHM | JWT algorithm | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Token expiration time | 30 |

## Error Handling

The API returns appropriate HTTP status codes:

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 201 | Created |
| 204 | No Content (successful deletion) |
| 400 | Bad Request (validation error) |
| 401 | Unauthorized (invalid/missing token) |
| 404 | Not Found |
| 422 | Unprocessable Entity (validation error) |
| 500 | Internal Server Error |

## Security Considerations

- Passwords are hashed using bcrypt before storage
- JWT tokens expire after 30 minutes (configurable)
- Users can only access their own tasks
- Input validation on all endpoints
- SQL injection protection via SQLAlchemy ORM

## License

MIT License
