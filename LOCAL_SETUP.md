# Local Development Setup Guide

This guide will help you run the AI Startup Co-Founder platform locally on your computer.

## Prerequisites

Before you start, make sure you have installed:

1. **Docker Desktop** - Download from https://www.docker.com/products/docker-desktop
2. **Git** - Download from https://git-scm.com/downloads
3. **Python 3.11+** (optional, for local development without Docker)
4. **Node.js 18+** (optional, for local development without Docker)

## Quick Start with Docker (Recommended)

This is the easiest way to run the entire project.

### Step 1: Navigate to Project Directory

Open your terminal/command prompt and navigate to the project folder:

```bash
cd "c:\Users\DELL\Desktop\AI co-founder"
```

### Step 2: Configure Backend Environment

Copy the backend environment template:

```bash
cd backend
copy .env.example .env
```

Edit the `.env` file with a text editor (Notepad, VS Code, etc.) and add your OpenAI API key:

```env
# Database (Docker will handle these)
DATABASE_URL=postgresql+asyncpg://ai_cofounder:ai_cofounder_password@postgres:5432/ai_cofounder

# JWT Keys (generate random strings)
JWT_SECRET_KEY=your_random_secret_key_here_at_least_32_characters_long
JWT_REFRESH_SECRET_KEY=your_random_refresh_secret_key_here_at_least_32_characters_long

# Google Gemini API Key (REQUIRED - get from https://makersuite.google.com/app/apikey)
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.5-flash-exp

# ChromaDB
CHROMA_HOST=chromadb
CHROMA_PORT=8000

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
```

**Important**: You MUST get a Gemini API key from https://makersuite.google.com/app/apikey and replace `your-gemini-api-key-here` with your actual key.

### Step 3: Configure Frontend Environment

Go back to the project root and configure the frontend:

```bash
cd ..
cd frontend
copy .env.example .env.local
```

Edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

### Step 4: Start All Services with Docker

Go back to the project root:

```bash
cd ..
```

Start all services (PostgreSQL, ChromaDB, Backend, Frontend):

```bash
docker-compose up -d
```

This will:
- Download and start PostgreSQL database
- Download and start ChromaDB (vector database)
- Build and start the FastAPI backend
- Build and start the Next.js frontend

### Step 5: Wait for Services to Start

Wait 2-3 minutes for all services to start. You can check the status:

```bash
docker-compose ps
```

All services should show "Up" status.

### Step 6: Run Database Migrations

The database needs to be initialized with tables:

```bash
docker-compose exec backend alembic upgrade head
```

### Step 7: Access the Application

Open your browser and go to:

**Frontend**: http://localhost:3000
**Backend API**: http://localhost:8000
**API Documentation**: http://localhost:8000/docs

### Step 8: Test the Application

1. **Register**: Click "Sign Up" and create an account
2. **Login**: Log in with your credentials
3. **Create Startup**: Create a new startup project
4. **Chat with AI**: Send messages to the AI co-founder
5. **Generate Documents**: Click "Generate Documents" to create reports
6. **View Score**: Check your startup score

## Alternative: Manual Setup (Without Docker)

If you prefer to run services manually instead of using Docker:

### Step 1: Start PostgreSQL and ChromaDB with Docker

```bash
cd "c:\Users\DELL\Desktop\AI co-founder"
docker-compose up postgres chromadb -d
```

### Step 2: Set Up Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` file with your Gemini API key and database URL:

```env
DATABASE_URL=postgresql+asyncpg://ai_cofounder:ai_cofounder_password@localhost:5432/ai_cofounder
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.5-flash-exp
JWT_SECRET_KEY=your_random_secret_key_here
JWT_REFRESH_SECRET_KEY=your_random_refresh_secret_key_here
CORS_ORIGINS=http://localhost:3000
```

Run migrations:

```bash
alembic upgrade head
```

Start the backend:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Step 3: Set Up Frontend

Open a new terminal:

```bash
cd "c:\Users\DELL\Desktop\AI co-founder\frontend"
npm install
copy .env.example .env.local
```

Edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

### Step 4: Access the Application

Open http://localhost:3000 in your browser.

## Troubleshooting

### Port Already in Use

If you see "port already in use" errors:

```bash
# Stop all services
docker-compose down

# Check what's using the ports
netstat -ano | findstr :3000
netstat -ano | findstr :8000
netstat -ano | findstr :5432

# Kill the process if needed (replace PID with actual process ID)
taskkill /PID <PID> /F
```

### Backend Not Starting

Check backend logs:

```bash
docker-compose logs backend
```

Common issues:
- Missing OpenAI API key in `.env`
- Database not ready (wait longer)
- Port conflicts

### Frontend Not Starting

Check frontend logs:

```bash
docker-compose logs frontend
```

Common issues:
- Missing dependencies (Docker will handle this)
- Port conflicts

### Database Connection Failed

Ensure PostgreSQL is running:

```bash
docker-compose ps postgres
```

If it's not running, restart it:

```bash
docker-compose restart postgres
```

### Gemini API Errors

Make sure:
- Your API key is valid and has credits
- The key is correctly set in `.env`
- You're using a supported model (gemini-2.5-flash-exp or gemini-pro)

## Stopping the Application

To stop all services:

```bash
docker-compose down
```

To stop and remove all data (fresh start):

```bash
docker-compose down -v
```

## Viewing Logs

To see logs from all services:

```bash
docker-compose logs -f
```

To see logs from a specific service:

```bash
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres
```

## Development Tips

### Hot Reload

The backend and frontend support hot reload when running manually (not in Docker). Changes to code will automatically reload.

### Database Access

To access the PostgreSQL database directly:

```bash
docker-compose exec postgres psql -U ai_cofounder -d ai_cofounder
```

### Reset Database

To reset the database:

```bash
docker-compose exec backend alembic downgrade base
docker-compose exec backend alembic upgrade head
```

## What You'll See

Once running, you'll have:

1. **Landing Page** at http://localhost:3000 - Hero section, features, how it works
2. **Login/Register** - User authentication
3. **Dashboard** - List of your startups
4. **Startup Workspace** - Chat with AI, view reports, check scores
5. **API Documentation** at http://localhost:8000/docs - Interactive API docs

## Next Steps After Local Setup

Once you have it running locally:

1. Test all features (chat, documents, scoring)
2. Review the code structure
3. Customize the UI/UX
4. Add your own features
5. When ready for production, follow DEPLOYMENT.md

## Getting Help

If you encounter issues:

1. Check the logs: `docker-compose logs`
2. Verify your `.env` files are configured correctly
3. Ensure Docker Desktop is running
4. Check that ports 3000, 8000, 5432, 8001 are available
5. Make sure you have a valid OpenAI API key

## Summary Checklist

- [ ] Docker Desktop installed and running
- [ ] OpenAI API key obtained
- [ ] Backend `.env` configured with API key
- [ ] Frontend `.env.local` configured
- [ ] Docker services started: `docker-compose up -d`
- [ ] Database migrations run: `docker-compose exec backend alembic upgrade head`
- [ ] Browser opened to http://localhost:3000
- [ ] User account created
- [ ] Startup project created
- [ ] AI chat tested
- [ ] Documents generated
- [ ] Startup score viewed
