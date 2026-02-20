# Kaninu — Digital Grocery Price Comparison for Israel

## What This Is
A web app (PoC) that lets users type a free-text grocery list and find the cheapest store for delivery in Tel Aviv. Compares prices across Shufersal, Rami Levy, Tiv Taam, and Victory.

## Tech Stack
- **Frontend**: React + TypeScript, mobile-first responsive design
- **Backend**: Python 3.12+ / FastAPI with Pydantic v2
- **Database**: PostgreSQL 16 (Docker locally, Cloud SQL in prod)
- **LLM**: OpenAI GPT-4o for free-text parsing and product matching
- **Deployment**: GCP (Cloud Run + Firebase Hosting)
- **Package manager**: npm for frontend, uv or pip for backend

## Key Directories
- `backend/app/models/` — Pydantic models (source of truth for all types)
- `backend/app/routers/` — FastAPI route handlers
- `backend/app/services/` — Business logic
- `backend/app/data/` — Price data pipeline and ingestion
- `frontend/src/types/` — Auto-generated TypeScript types from Pydantic models
- `frontend/src/i18n/` — Hebrew and English translations
- `research/` — Research findings (price data, delivery fees, cart autofill)
- `plan.md` — Living checklist, update after completing tasks

## Code Style

### Python (Backend)
- Python 3.12+, type hints on ALL functions
- Pydantic v2 models for all data structures
- Async FastAPI routes
- Snake_case for variables and functions, PascalCase for classes
- Docstrings on public functions
- Use `ruff` for linting and formatting

### TypeScript (Frontend)
- Strict TypeScript — no `any` types
- Functional components with hooks only
- camelCase for variables/functions, PascalCase for components
- Props interfaces defined next to components
- Use named exports

### Shared Types
- Pydantic models are the source of truth
- TypeScript types are GENERATED from Pydantic models — never manually written
- API request/response types must match exactly between frontend and backend
- Run the type generation script after any model changes

## Commands

### Backend
```bash
cd backend
docker compose up -d          # Start Postgres
uvicorn app.main:app --reload # Run dev server
ruff check .                  # Lint
ruff format .                 # Format
pytest                        # Run tests
```

### Frontend
```bash
cd frontend
npm install                   # Install deps
npm run dev                   # Dev server
npm run build                 # Production build
npm run lint                  # Lint
npm run typecheck             # Type check
```

### Type Generation
```bash
# Run from project root after changing Pydantic models
python scripts/generate_types.py
```

## Critical Rules

1. **Never assume — ask the user** when uncertain about requirements, schema, UX, or architecture decisions.
2. **Types flow one direction**: Pydantic → TypeScript. Never hand-write TypeScript types for API contracts.
3. **Bilingual**: All user-facing strings must go through i18n. Support Hebrew (RTL) and English (LTR).
4. **Quantity normalization**: Price comparisons must always compare equivalent quantities across stores. Never show misleading comparisons.
5. **Mobile-first**: Design for small screens first, then scale up.
6. **Free-text UX**: The grocery list input must feel like a notepad/notes app — no rigid forms, dropdowns, or quantity spinners for the initial input.
7. **Research before building**: For price data, delivery fees, and cart autofill — research first, write findings to `research/`, get user approval, then implement.
8. **Update plan.md**: After completing a task or phase, check it off in `plan.md`.

## Don't Do This
- Don't create API endpoints without defining Pydantic request/response models first
- Don't hardcode Hebrew or English strings in components — use i18n
- Don't skip the type generation step after model changes
- Don't implement cart autofill yet — research only for now
- Don't commit secrets or API keys — use environment variables
- Don't build auth — PoC has no authentication

## When Compacting
Always preserve: the current phase we're working on, modified files list, any pending user questions, the contents of plan.md, and the tech stack decisions made so far.