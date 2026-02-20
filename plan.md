# Kaninu — Project Plan

## Phase 0: Research ✅
- [x] Research Israeli government price transparency data (מחירון)
  - Data formats, hosting, update frequency, store coverage
  - Findings: `research/price-data-findings.md`
- [x] Research delivery fee structures for all 4 stores (Tel Aviv)
  - Findings: `research/delivery-fees.md`
- [x] Present findings to user for approval

## Phase 1: Foundation ✅
- [x] Set up Docker Compose with PostgreSQL
- [x] FastAPI skeleton with health check
- [x] React app skeleton with Vite + TypeScript
- [x] Bilingual support (react-i18next, Hebrew/English, RTL)
- [x] Shared type generation pipeline (Pydantic → OpenAPI → openapi-typescript)

### Tech Decisions Made
- **Frontend tooling**: Vite
- **i18n**: react-i18next with language detector
- **State management**: React Context + hooks (for PoC)
- **Type generation**: FastAPI OpenAPI spec → openapi-typescript
- **Python packaging**: uv
- **Data pipeline library**: il-supermarket-scraper (for price data ingestion)

## Phase 2: Data Layer ← CURRENT
- [x] Design database schema (approved by user)
  - 7 tables: chains, stores, products, prices, delivery_fees, promotions, promotion_items
  - Auto-created on startup, seeded with chain + delivery fee data
  - SQLAlchemy ORM models in `backend/app/models/tables.py`
  - Pydantic API schemas in `backend/app/models/schemas.py`
- [ ] Implement price data ingestion pipeline
- [ ] Normalize product data across stores
- [ ] Build data update mechanism

## Phase 3: Core Feature
- [ ] Free-text grocery list input UI (notepad-like UX)
- [ ] OpenAI GPT-4o integration for list parsing
- [ ] Product matching against store catalogs
- [ ] Price comparison engine with quantity normalization
- [ ] Results display (total basket + item-by-item breakdown)

## Phase 4: Polish
- [ ] Delivery fee integration into totals
- [ ] "Product not found" indicators and notes
- [ ] Mobile-responsive design refinements
- [ ] Error handling and edge cases

## Stretch: Cart Autofill Research
- [ ] Research feasibility for each store (don't implement)
- [ ] Document findings in `research/cart-autofill-feasibility.md`
