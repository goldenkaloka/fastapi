# MwanachuoCopilot RAG Service

AI-powered study assistant microservice using FastAPI, LangChain, and Google Gemini.

## Features

- 📄 **Document Processing**: Extract text from PDF & DOCX
- 🔍 **RAG (Retrieval-Augmented Generation)**: Semantic search with pgvector
- 🤖 **Gemini AI**: Powered by Google's free LLM API
- 🌊 **Streaming Responses**: Real-time AI answers via Server-Sent Events
- 🐳 **Docker Ready**: Easy deployment with Docker Compose

## Quick Start

### 1. Setup Environment

```bash
cp .env.example .env
# Edit .env with your keys
```

### 2. Run with Docker

```bash
docker-compose up
```

### 3. Test API

```bash
curl http://localhost:8000/api/v1/health
```

## API Endpoints

### Health Check
```
GET /api/v1/health
```

### Upload & Analyze Document
```
POST /api/v1/notes/upload
Content-Type: multipart/form-data

file: <PDF or DOCX file>
note_id: <UUID>
course_id: <UUID>
```

### Query with RAG (Streaming)
```
POST /api/v1/copilot/query
Content-Type: application/json

{
  "question": "What is GDP?",
  "note_id": "<UUID>",
  "course_id": "<UUID>",
  "history": []
}
```

Response: Server-Sent Events stream

### Semantic Search
```
POST /api/v1/copilot/search
Content-Type: application/json

{
  "query": "macroeconomics concepts",
  "course_id": "<UUID>",
  "limit": 10
}
```

## Tech Stack

- **FastAPI**: Modern async Python web framework
- **LangChain**: RAG framework
- **Google Gemini**: Free LLM (gemini-pro) & embeddings (text-embedding-004)
- **pgvector**: PostgreSQL vector similarity search
- **Redis**: Caching (optional)
- **Docker**: Containerization

## Deployment

### Railway (Recommended)
1. Connect GitHub repo
2. Add environment variables
3. Deploy automatically

### Fly.io
```bash
fly launch
fly deploy
```

## Development

Install dependencies:
```bash
pip install -r requirements.txt
```

Run locally:
```bash
uvicorn app.main:app --reload
```

## Environment Variables

Required:
- `SUPABASE_URL`: Your Supabase project URL
- `SUPABASE_KEY`: Supabase anon key
- `SUPABASE_HOST`: Database host (db.xxx.supabase.co)
- `SUPABASE_PASSWORD`: Database password
- `GOOGLE_API_KEY`: Gemini API key from Google AI Studio

Optional:
- `REDIS_URL`: Redis connection string
- `ENVIRONMENT`: development/production

## Get Gemini API Key (Free)

1. Visit https://ai.google.dev/
2. Click "Get API Key in Google AI Studio"
3. Create new key
4. Copy to `.env`

**Limits**: 60 req/min, 1500 req/day (free tier)

## License

MIT
