# FastAPI Testing Guide - Alternative Approaches

## Issue
Docker Desktop on Windows is experiencing API version compatibility issues (v1.51 error). This prevents using docker-compose with Redis.

## Solution Options

### Option 1: Use Simplified Docker Compose (Recommended)
I've created `docker-compose.simple.yml` without Redis dependency:

```powershell
# Start the API server
docker-compose -f docker-compose.simple.yml up

# In another terminal, test the health endpoint
curl http://localhost:8000/api/v1/health
```

### Option 2: Run Without Docker (Local Python)
If you have Python 3.11+ installed:

```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload

# Test in another terminal
curl http://localhost:8000/api/v1/health
```

### Option 3: Test with Built Docker Image Directly
```powershell
# Run the container without compose
docker run --rm -p 8000:8000 --env-file .env rag-service-rag-api

# Test in another terminal
curl http://localhost:8000/api/v1/health
```

### Option 4: Fix Docker Desktop API Version
The root cause is Docker Desktop API version mismatch. Try:

1. **Update Docker Desktop**: Download latest version from docker.com
2. **Restart Docker Desktop**: Right-click system tray icon → Restart
3. **Check Docker version**:
   ```powershell
   docker version
   docker-compose version
   ```

## Testing the Health Endpoint

Once the server is running, you should get:

```json
{
  "status": "healthy",
  "service": "MwanachuoCopilot RAG API",
  "version": "1.0.0"
}
```

## Testing Other Endpoints

### Upload Document
```powershell
curl -X POST http://localhost:8000/api/v1/notes/upload `
  -F "file=@path/to/document.pdf" `
  -F "note_id=123e4567-e89b-12d3-a456-426614174000" `
  -F "course_id=123e4567-e89b-12d3-a456-426614174001"
```

### Query with RAG
```powershell
curl -X POST http://localhost:8000/api/v1/copilot/query `
  -H "Content-Type: application/json" `
  -d '{
    "question": "What is GDP?",
    "note_id": "123e4567-e89b-12d3-a456-426614174000",
    "course_id": "123e4567-e89b-12d3-a456-426614174001",
    "history": []
  }'
```

## Running Tests

### With pytest (if virtual environment is set up)
```powershell
# Activate venv first
.\venv\Scripts\Activate.ps1

# Run tests
python -m pytest -v
```

## Files Modified
- [docker-compose.yml](file:///c:/Users/Administrator/Desktop/mwanachuo/rag-service/docker-compose.yml) - Removed obsolete `version` attribute
- [docker-compose.simple.yml](file:///c:/Users/Administrator/Desktop/mwanachuo/rag-service/docker-compose.simple.yml) - New simplified config without Redis
