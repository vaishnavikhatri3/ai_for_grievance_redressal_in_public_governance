## 📋 Environment Variables Reference

### Backend Configuration

Create a `.env` file in the `backend` directory:

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://postgres:postgres@localhost:5432/samadhan_setu` | ✅ Yes |
| `SECRET_KEY` | JWT secret key (change in production!) | `samadhan-setu-secret-key-change-in-production` | ✅ Yes |
| `SBERT_MODEL_NAME` | Sentence transformer model | `sentence-transformers/all-MiniLM-L6-v2` | ❌ No |
| `SIMILARITY_THRESHOLD` | Duplicate detection threshold (0-1) | `0.75` | ❌ No |
| `DUPLICATE_THRESHOLD` | Exact duplicate threshold (0-1) | `0.90` | ❌ No |
| `CLASSIFICATION_MODEL_NAME` | Zero-shot classification model | `typeform/distilbert-base-uncased-mnli` | ❌ No |
| `CLASSIFICATION_CONFIDENCE_THRESHOLD` | ML confidence threshold (0-1) | `0.60` | ❌ No |
| `EMBEDDING_BATCH_SIZE` | Batch size for embeddings | `32` | ❌ No |

### Frontend Configuration

Create a `.env.local` file in the `frontend` directory:

| Variable | Description | Example |
|----------|-------------|---------|
| `NEXT_PUBLIC_API_URL` | Backend API URL | `http://localhost:8000` (dev)<br/>`https://api.yourdomain.com` (prod) |



## 🏗️ Architecture

```
├── AI-services/            # AI Microservices
│   ├── classification/     # Hybrid DistilBERT Classifier
│   └── similarity/         # SBERT Similarity Detection
│
├── backend/                 # FastAPI Python Backend
│   ├── app/
│   │   ├── services/       # AI Services (Auto-Assignment, Heatmap, Clustering)
│   │   ├── models/         # SQLAlchemy Models (+ Teams, TaskAssignments)
│   │   ├── routers/        # API Routes (+ Assignments, Analytics)
│   │   ├── schemas/        # Pydantic Schemas
│   │   └── main.py         # FastAPI Application
│   └── seed_data.py        # Demo Data Seeder
│
├── frontend/               # Next.js React Frontend
│   └── src/
│       ├── app/           # App Router Pages
│       ├── components/    # Shared Components
│       └── lib/           # API Client & Auth
```

## 🚀 Quick Start

### 1. Setup PostgreSQL Database

**Option A: Using psql (Command Line)**
```bash
# Start PostgreSQL service (Windows)
net start postgresql-x64-14

# Create database
psql -U postgres
CREATE DATABASE samadhan_setu;
\q
```

**Option B: Using pgAdmin (GUI)**
1. Open pgAdmin and connect to your PostgreSQL server
2. Right-click "Databases" → Create → Database
3. Name it `samadhan_setu`

**Configure Database Connection:**
```bash
# Windows
set DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/samadhan_setu

# Linux/Mac
export DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/samadhan_setu
```

### 2. Clone & Setup Backend

```bash
cd backend

# Create virtual environment (strongly recommended)
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies (first run may take 5-10 minutes for AI models)
pip install -r requirements.txt

# Setup environment variables
copy .env.example .env  # Windows
# cp .env.example .env  # Linux/Mac

# Edit .env file with your database credentials
# DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/samadhan_setu

# Initialize database schema
python create_db.py

# Seed demo data (optional but recommended for testing)
python seed_data.py

# Start backend server
uvicorn app.main:app --reload
```

✅ Backend will run at: `http://localhost:8000`

📚 API Docs: `http://localhost:8000/docs`

> **Note**: First run will download AI models (~2GB). Ensure stable internet connection.

### 3. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Create environment file (optional for local development)
# For production, set NEXT_PUBLIC_API_URL to your backend URL
echo NEXT_PUBLIC_API_URL=http://localhost:8000 > .env.local

# Start development server
npm run dev
```

✅ Frontend will run at: `http://localhost:3000`

## 🔑 Demo Credentials

| Role | Email | Password |
|------|-------|----------|
| 👤 Citizen | citizen@demo.com | demo123 |
| 👮 Officer (Roads) | officer@roads.gov.in | demo123 |
| 👮 Officer (Water) | officer@water.gov.in | demo123 |
| 🔧 Admin | admin@samadhan.gov.in | demo123 |

## 🧠 AI Services Modules

We have implemented **two advanced AI services** to make the platform intelligent and efficient:

### 1. Hybrid Classification Service
*   **Goal**: Automatically tag complaints (e.g., "Wire sparking" → "Electricity").
*   **Tech**: **DistilBERT (Zero-Shot)** + **Rule-Based Fallback**.
*   **Logic**:
    1.  Uses `distilbert-base-uncased-mnli` to understand context.
    2.  If confidence < 60%, falls back to keyword rules (Safety Net).
    3.  Ensures **High Accuracy** vs **High Reliability**.

### 2. Similarity Detection Service
*   **Goal**: Detect duplicate complaints in real-time to save officer time.
*   **Tech**: **SBERT (`all-MiniLM-L6-v2`)** + **Cosine Similarity**.
*   **Logic**:
    1.  Converts complaint text into 384-dimensional vector embeddings.
    2.  Compares with existing database embeddings.
    3.  Flags matches with > 75% semantic similarity (e.g., "Water leaking" ≈ "Burst pipe").

### 3. Urgency & Severity Detection Service
*   **Goal**: Intelligently assess time-sensitivity (urgency) and impact (severity) of complaints.
*   **Tech**: **DistilBERT (Zero-Shot)** with **Partial ML Acceptance**.
*   **Logic**:
    1.  Runs two independent zero-shot classifications for urgency and severity.
    2.  Uses ML result if confidence is high (≥65% for urgency, ≥60% for severity).
    3.  Falls back to rule-based scoring when ML is uncertain.

### 4. AI Auto-Assignment Service 🆕
*   **Goal**: Automatically assign complaints to optimal team based on workload.
*   **Tech**: Load-Scoring Algorithm + SLA Awareness.
*   **Logic**:
    ```
    Load Score = (active_tasks / capacity) + priority_weight + deadline_pressure
    ```
    1.  Calculates load score for each available team.
    2.  Assigns to team with lowest score that covers the ward.
    3.  Auto-reassigns if SLA breach risk detected.

### 5. AI Heatmap Analytics Service 🆕
*   **Goal**: Visualize issue density for proactive governance.
*   **Tech**: Aggregation + Semantic Clustering.
*   **Features**:
    *   Category-wise heatmaps (which issues are most common)
    *   Locality-wise heatmaps (which areas have most issues)
    *   Recurring issue detection (identify systemic problems)
    *   Time-trend analysis

### 6. AI-Generated Insights Service (Task #8) 🆕
*   **Goal**: Find hidden "clusters" of problems for proactive governance.
*   **Tech**: **SBERT (`all-MiniLM-L6-v2`)** + **K-Means Clustering**.
*   **Logic**:
    1.  Groups complaints using a dynamic K-Means approach (`K = sqrt(N)`).
    2.  Extracts top keywords and locations from each cluster.
    3.  Generates descriptive summaries like "Recurring Pipe issues in Ward 5".
    4.  Excludes "Isolated Issues" (noise) to highlight meaningful trends.

### Why Hybrid ML + Rule-Based?
> Public governance systems require reliability. ML predictions are used only when confidence is high. Otherwise, deterministic rules ensure safe, explainable decision-making.

### 6. Priority Calculation Logic
Samadhan Setu uses a **transparent, transparent scoring formula** (not a black box) to ensure fairness, accountability, and explainability in public governance.

**The Formula:**
`Priority Score = (0.4 × Urgency) + (0.4 × Severity) + (0.2 × Normalized Crowd Impact)`

*   **Urgency & Severity**: Detected by AI Service #3 (Low=1, Medium=2, High=3).
*   **Normalized Crowd Impact**: Calculated as `min(upvotes, 10) / 10`. This ensures that citizen feedback influences priority but never dominates risk assessment.
*   **Governance Safety Rule**: A hard safety rule prevents any incident flagged as "Low" urgency AND "Low" severity from ever reaching "High" priority, regardless of the number of upvotes. This prevents "popularity gaming" of the system for minor issues.

**Priority Levels & SLA Deadlines:**
| Score Range | Priority Level | SLA Deadline |
| :--- | :--- | :--- |
| Score ≥ 2.5 | **High** | 24 Hours |
| Score ≥ 1.7 | **Medium** | 72 Hours |
| Score < 1.7 | **Low** | 7 Days (168 Hours) |

---


## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 16.1, React 19, Tailwind CSS 4, Lucide Icons |
| Maps | Leaflet, React-Leaflet |
| Backend | FastAPI, SQLAlchemy, Pydantic |
| Database | PostgreSQL 14+ |
| Auth | JWT with Argon2 hashing |
| AI (Classification) | **DistilBERT** (Hugging Face Transformers) |
| AI (Similarity) | **SBERT** (Sentence Transformers) |
| AI (Clustering) | **K-Means** (scikit-learn) |
| ML Framework | PyTorch 2.0+ |


## 📄 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login with credentials
- `GET /api/auth/me` - Get current user profile

### Citizens
- `POST /api/complaints` - Submit new complaint
- `GET /api/complaints/my` - Get user's complaints
- `GET /api/complaints/public` - Community feed
- `POST /api/complaints/{id}/upvote` - Upvote complaint

### Department
- `GET /api/department/complaints` - Get assigned complaints
- `PUT /api/department/complaints/{id}/status` - Update status

### Admin
- `GET /api/admin/stats` - Dashboard statistics
- `GET /api/admin/departments` - List departments
- `POST /api/admin/mappings` - Create category mapping

### Assignments 🆕
- `GET /api/assignments/teams` - List all teams


- `GET /api/assignments/team/{id}` - Get team's assignments
- `POST /api/assignments/{id}/override` - Manual override
- `POST /api/assignments/check-reassignments` - Trigger AI check

### Analytics 🆕
- `GET /api/analytics/heatmap/category` - Category heatmap
- `GET /api/analytics/heatmap/locality` - Locality heatmap
- `GET /api/analytics/clusters` - Similar complaint clusters
- `GET /api/analytics/recurring-issues` - Recurring patterns
- `GET /api/analytics/summary` - Dashboard summary