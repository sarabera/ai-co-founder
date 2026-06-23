# AI Startup Co-Founder

An intelligent AI platform that helps entrepreneurs transform ideas into real businesses by acting as a virtual founding team.

## 🚀 Features

- **Multi-Agent AI System**: Specialized AI agents (CEO, Market Research, Product Manager, Business Model, Marketing, Technical Architect)
- **Agent Collaboration**: Agents work together to analyze, plan, and execute startup tasks
- **Startup Workspace**: Complete workspace for managing your startup idea
- **Document Generation**: Auto-generate business plans, pitch decks, PRDs, and more
- **Startup Scoring**: AI-powered evaluation of your startup's potential
- **Interactive Roadmap**: Visual roadmap with milestones and tasks
- **Real-time Chat**: Stream conversations with your AI co-founder

## 🏗️ Architecture

- **Frontend**: Next.js 14, TypeScript, Tailwind CSS, shadcn/ui
- **Backend**: FastAPI, Python 3.11+
- **Database**: PostgreSQL 15+
- **Vector DB**: ChromaDB
- **AI Framework**: LangGraph
- **LLM**: OpenAI GPT-4

## 📁 Project Structure

```
ai-co-founder/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   ├── core/          # Core functionality
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── agents/        # AI agents
│   │   └── services/      # Business logic
│   ├── tests/             # Backend tests
│   └── alembic/           # Database migrations
├── frontend/              # Next.js frontend
│   ├── app/              # Next.js app directory
│   ├── components/       # React components
│   ├── lib/              # Utilities
│   └── public/           # Static assets
├── docker/               # Docker configurations
└── docs/                 # Documentation
```

## 🛠️ Development Setup

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Docker & Docker Compose
- OpenAI API key

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Run database migrations
alembic upgrade head

# Start development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local
# Edit .env.local with your configuration

# Start development server
npm run dev
```

### Docker Setup

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

### E2E Tests
```bash
npm run test:e2e
```

## 📚 API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔐 Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/aicofounder
OPENAI_API_KEY=your_openai_api_key
JWT_SECRET_KEY=your_jwt_secret
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=30
CHROMADB_HOST=localhost
CHROMADB_PORT=8001
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## 🚀 Deployment

See [deployment.md](docs/deployment.md) for detailed deployment instructions.

## 📖 Documentation

- [Architecture](architecture.md)
- [Database Schema](database-schema.md)
- [Implementation Roadmap](implementation-roadmap.md)
- [API Documentation](docs/api.md)
- [Agent Documentation](docs/agents.md)

## 🤝 Contributing

This is a private project. Contact the maintainers for contribution guidelines.

## 📄 License

Proprietary - All rights reserved

## 👥 Team

- Product Architect & CTO
- Full-stack Engineers
- AI/ML Engineers

## 🎯 Roadmap

See [implementation-roadmap.md](implementation-roadmap.md) for the complete development roadmap.
