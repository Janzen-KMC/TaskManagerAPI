"""
TaskManagerAPI - Main FastAPI application entry point
A task management API built with Clean Architecture principles
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
import uvicorn

app = FastAPI(
    title="TaskManagerAPI",
    description="A task management API with Clean Architecture",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for demo (replace with proper database in production)
tasks_db: List[Dict[str, Any]] = []
task_counter = 1


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to TaskManagerAPI",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "TaskManagerAPI"
    }


@app.get("/tasks", response_model=List[Dict[str, Any]])
async def get_tasks():
    """Get all tasks"""
    return tasks_db


@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    """Get a specific task by ID"""
    task = next((task for task in tasks_db if task["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/tasks", status_code=201)
async def create_task(task_data: Dict[str, Any]):
    """Create a new task"""
    global task_counter
    
    new_task = {
        "id": task_counter,
        "title": task_data.get("title", ""),
        "description": task_data.get("description", ""),
        "completed": False
    }
    
    tasks_db.append(new_task)
    task_counter += 1
    
    return new_task


@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task_data: Dict[str, Any]):
    """Update an existing task"""
    task_index = next((i for i, task in enumerate(tasks_db) if task["id"] == task_id), None)
    if task_index is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Update task fields
    tasks_db[task_index].update({
        "title": task_data.get("title", tasks_db[task_index]["title"]),
        "description": task_data.get("description", tasks_db[task_index]["description"]),
        "completed": task_data.get("completed", tasks_db[task_index]["completed"])
    })
    
    return tasks_db[task_index]


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    task_index = next((i for i, task in enumerate(tasks_db) if task["id"] == task_id), None)
    if task_index is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    deleted_task = tasks_db.pop(task_index)
    return {"message": "Task deleted successfully", "task": deleted_task}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)