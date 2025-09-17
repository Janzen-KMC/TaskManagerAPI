# TaskManagerAPI

A modern Task Management API built with FastAPI and Clean Architecture principles.

## 🚀 Features

- **RESTful API**: Complete CRUD operations for task management
- **FastAPI Framework**: High-performance async API with automatic documentation
- **Clean Architecture**: Organized codebase following domain-driven design
- **Docker Support**: Multi-environment containerization (dev, staging, production)
- **CI/CD Ready**: GitHub Actions workflow for automated builds and deployments
- **API Documentation**: Automatic OpenAPI/Swagger documentation

## 📋 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get specific task |
| POST | `/tasks` | Create new task |
| PUT | `/tasks/{id}` | Update task |
| DELETE | `/tasks/{id}` | Delete task |

## 🛠️ Quick Start

### Prerequisites
- Python 3.11+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Janzen-KMC/TaskManagerAPI.git
   cd TaskManagerAPI
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   .\\venv\\Scripts\\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   uvicorn src.TaskManagerAPI.main:app --reload
   ```

5. **Access the API**
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## 🐳 Docker Usage

### Development
```bash
docker build -f Dockerfile.dev -t taskmanagerapi:dev .
docker run -p 8000:8000 taskmanagerapi:dev
```

### Production
```bash
docker build -t taskmanagerapi:latest .
docker run -p 8000:8000 taskmanagerapi:latest
```

## 🧪 Testing

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest

# Run with coverage
pytest --cov=src
```

## 📁 Project Structure

```
TaskManagerAPI/
├── src/
│   └── TaskManagerAPI/
│       ├── __init__.py
│       ├── main.py                 # FastAPI application
│       ├── domain/                 # Domain layer
│       │   └── entities/
│       ├── application/            # Application layer
│       │   └── use_cases/
│       └── infrastructure/         # Infrastructure layer
│           └── api/
│               └── routes/
├── tests/                          # Test suite
│   ├── unit/
│   └── integration/
├── requirements.txt                # Production dependencies
├── requirements-dev.txt           # Development dependencies
├── Dockerfile                     # Production container
├── Dockerfile.dev                # Development container
├── docker-compose.yml            # Docker composition
└── README.md
```

## 🔧 Development

### Code Style
```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint code
flake8 src/ tests/

# Type checking
mypy src/
```

### Environment Variables
Create a `.env` file in the project root:
```env
# API Configuration
API_TITLE=TaskManagerAPI
API_VERSION=1.0.0
DEBUG=true

# Database (when implemented)
DATABASE_URL=sqlite:///./tasks.db
```

## 🚀 Deployment

### GitHub Actions CI/CD
The project includes automated CI/CD pipeline:

- **Development**: Push to `development` branch triggers dev build
- **Staging**: Create `v*.*.*-alpha` tag for staging deployment
- **Production**: Create `v*.*.*` tag for production deployment

### Manual Deployment
1. Build the Docker image:
   ```bash
   docker build -t taskmanagerapi:v1.0.0 .
   ```

2. Push to registry:
   ```bash
   docker tag taskmanagerapi:v1.0.0 ghcr.io/janzen-kmc/taskmanagerapi:v1.0.0
   docker push ghcr.io/janzen-kmc/taskmanagerapi:v1.0.0
   ```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 API Usage Examples

### Create a Task
```bash
curl -X POST "http://localhost:8000/tasks" \\
     -H "Content-Type: application/json" \\
     -d '{
       "title": "Complete project documentation",
       "description": "Write comprehensive README and API documentation"
     }'
```

### Get All Tasks
```bash
curl -X GET "http://localhost:8000/tasks"
```

### Update a Task
```bash
curl -X PUT "http://localhost:8000/tasks/1" \\
     -H "Content-Type: application/json" \\
     -d '{
       "title": "Complete project documentation",
       "description": "Write comprehensive README and API documentation",
       "completed": true
     }'
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Author

- **Janzen Estrada** - [Janzen-KMC](https://github.com/Janzen-KMC)

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Clean Architecture principles
- Docker containerization
- GitHub Actions CI/CD