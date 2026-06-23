# Manual Setup Guide (Without Docker)

This guide will help you run the AI Startup Co-Founder platform manually without Docker.

## Prerequisites

- Python 3.11+ installed
- Node.js 18+ installed
- PostgreSQL 15+ installed (or use Docker for just the database)
- Google Gemini API key from https://makersuite.google.com/app/apikey

## Option 1: Full Manual Setup (Everything Local)

### Step 1: Install PostgreSQL

If you don't have PostgreSQL installed locally, download from: https://www.postgresql.org/download/windows/

During installation:
- Set password: `postgres`
- Port: `5432`
- Create database: `aicofounder`

### Step 2: Set Up Backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Configure Backend Environment

Copy the environment template:

```powershell
copy .env.example .env
```

Edit `.env` file:

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/aicofounder
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.5-flash-exp
JWT_SECRET_KEY=your-super-secret-jwt-key-min-32-chars
JWT_REFRESH_SECRET_KEY=your-refresh-secret-key-min-32-chars
CORS_ORIGINS=http://localhost:3000
```

### Step 4: Run Database Migrations

```powershell
alembic upgrade head
```

### Step 5: Start Backend

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Keep this terminal open. Backend will be running at http://localhost:8000

### Step 6: Set Up Frontend (New Terminal)

Open a new PowerShell window:

```powershell
cd frontend
npm install
```

### Step 7: Configure Frontend Environment

```powershell
copy .env.example .env.local
```

Edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

### Step 8: Start Frontend

```powershell
npm run dev
```

Keep this terminal open. Frontend will be running at http://localhost:3000

### Step 9: Access the Application

Open your browser to: http://localhost:3000

## Option 2: Hybrid Setup (Docker for Database Only)

Use Docker only for PostgreSQL and ChromaDB, run backend/frontend manually.

### Step 1: Start Database Services with Docker

```powershell
docker-compose up postgres chromadb -d
```

### Step 2: Set Up Backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env`:

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/aicofounder
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.5-flash-exp
JWT_SECRET_KEY=your-super-secret-jwt-key-min-32-chars
JWT_REFRESH_SECRET_KEY=your-refresh-secret-key-min-32-chars
CORS_ORIGINS=http://localhost:3000
CHROMADB_HOST=localhost
CHROMADB_PORT=8001
```

### Step 3: Run Migrations

```powershell
alembic upgrade head
```

### Step 4: Start Backend

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Step 5: Set Up Frontend (New Terminal)

```powershell
cd frontend
npm install
copy .env.example .env.local
```

Edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

### Step 6: Start Frontend

```powershell
npm run dev
```

### Step 7: Access the Application

Open your browser to: http://localhost:3000

## Quick Start Commands

### Full Manual Setup

```powershell
# Terminal 1 - Backend
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your Gemini API key
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Frontend
cd frontend
npm install
copy .env.example .env.local
# Edit .env.local
npm run dev
```

### Hybrid Setup (Recommended)

```powershell
# Terminal 1 - Database
docker-compose up postgres chromadb -d

# Terminal 2 - Backend
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your Gemini API key
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 3 - Frontend
cd frontend
npm install
copy .env.example .env.local
# Edit .env.local
npm run dev
```

## Troubleshooting

### Backend Won't Start

**Issue: Database connection failed**
- Make sure PostgreSQL is running
- Check DATABASE_URL in `.env`
- Verify database exists: `psql -U postgres -c "CREATE DATABASE aicofounder;"`

**Issue: Module not found**
- Make sure virtual environment is activated: `.\venv\Scripts\activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Frontend Won't Start

**Issue: Port 3000 already in use**
```powershell
# Find and kill process using port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

**Issue: npm install fails**
- Delete `node_modules` folder and try again
- Clear npm cache: `npm cache clean --force`

### Database Issues

**Reset database**:
```powershell
cd backend
alembic downgrade base
alembic upgrade head
```

**Access database directly**:
```powershell
psql -U postgres -d aicofounder
```

## Stopping the Application

### Full Manual Setup

```powershell
# Stop backend (Ctrl+C in backend terminal)
# Stop frontend (Ctrl+C in frontend terminal)
# Stop PostgreSQL if installed locally
```

### Hybrid Setup

```powershell
# Stop backend (Ctrl+C in backend terminal)
# Stop frontend (Ctrl+C in frontend terminal)
docker-compose down
```

## Development Tips

### Hot Reload

Both backend and frontend support hot reload when running manually. Changes to code will automatically reload.

### Backend Logs

Backend logs will appear in the terminal where you ran `uvicorn`.

### Frontend Logs

Frontend logs will appear in the terminal where you ran `npm run dev`.

### Database Access

To access the PostgreSQL database directly:
```powershell
psql -U postgres -d aicofounder
```

## Testing the Application

1. Open http://localhost:3000
2. Click "Sign Up" and create an account
3. Log in with your credentials
4. Create a new startup project
5. Chat with the AI agents
6. Generate documents
7. View your startup score

## Next Steps

Once running manually:
- Test all features
- Customize the UI
- Add your own features
- When ready for production, follow DEPLOYMENT.md
