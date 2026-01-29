import sys
from unittest.mock import MagicMock

# Mock external services to prevent connection attempts during import
sys.modules["google.generativeai"] = MagicMock()
mock_langchain_google = MagicMock()
sys.modules["langchain_google_genai"] = mock_langchain_google
sys.modules["langchain_community.vectorstores.pgvector"] = MagicMock()

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "MwanachuoCopilot RAG API",
        "version": "1.0.0"
    }
