# FastAPI Task Management API — Beginner Trainer Guide

A **simple, beginner-friendly** Task Management API built for teaching Day 1 & Day 2 FastAPI concepts step by step:
**FastAPI + Pydantic v2 + SQLAlchemy 2.x (SQLite) + Dependency Injection + JWT Auth**.

---

## 1. Syllabus Progress Check (Your Original Day 1 Repo vs Now)

| # | Syllabus Section | Day 1 Completed | % Done (Day 1) | What Was Needed (Now Added) |
|---|---|---|---|---|
| **1** | Backend & API Fundamentals | Basic JSON example in README, basic `POST`/`GET`/`PUT`/`DELETE`, `201` on `POST`. | ~50% | RESTful URLs (`/tasks/{task_id}`), full status codes (`200`, `201`, `204`, `401`, `403`, `404`, `409`, `422`), theory notes below. |
| **2** | Python Env & App Setup | `env` venv, `fastapi`, `uvicorn`, `requirements.txt`, `main.py`, `app = FastAPI()`. | ~80% | App metadata (`title`, `description`, `version`), updated `requirements.txt`, clean `.gitignore`. |
| **3** | Path Ops, Params & Requests | Decorators, basic path param (`task_id: int`), query params (`skip`, `limit`), JSON body. | ~45% | Add `Path(...)`, `Query(...)`, filtering (`completed`, `priority`), search (`search`), form login (`OAuth2PasswordRequestForm`). *(Mention `PATCH`, `Header`, `Cookie`, `File` conceptually as optional extras.)* |
| **4** | Pydantic Models & Validation | Basic `Task` & `TaskResponse` (`str`, `int`, `bool`). | ~25% | `TaskBase` inheritance, `TaskCreate`/`TaskResponse`, `Field` limits, `EmailStr`, `@field_validator`, `ConfigDict(from_attributes=True)`, hide `hashed_password`. |
| **5** | Routers, Dependencies & Architecture | `routers/` & `schemas/` packages, `APIRouter`, `include_router`. | ~40% | Add `database.py`, `models.py`, `auth.py`, yield-based `Depends(get_db)`, `Depends(get_current_user)`, `lifespan` startup/shutdown. |
| **6** | Relational DB & SQLAlchemy ORM | Rough `students`/`dpt` notes in README only. | ~10% | Engine, `SessionLocal`, `DeclarativeBase`, `Mapped`/`mapped_column`, `User`–`Task` (1:N), full CRUD, filter/search/pagination, `commit`/`refresh`/`rollback`, `IntegrityError` -> `409`. |
| **Bonus** | Auth & Authorization | Not started. | 0% | Password hashing, JWT login, protected routes (`401`), task ownership check (`403`). |

**Overall Day 1 Progress:** **~42%** across Sections 1–6 (strong start on Setup & basic Routing; main gaps were Pydantic validation, `Depends`/lifespan, SQLAlchemy CRUD, and Auth).

---

## 2. Simple Project Structure (Easy for Newbies!)

```text
FastApi_task_management/
├── main.py            # Starts the app, sets title/version, creates tables, registers routers
├── database.py        # Connects to SQLite, creates SessionLocal & get_db() yield dependency
├── models.py          # Database tables: User and Task (1-to-Many relationship)
├── auth.py            # Password hashing, JWT token, and get_current_user() dependency
├── schemas/
│   ├── __init__.py
│   ├── user.py        # UserCreate, UserResponse, Token
│   └── task.py        # TaskBase, TaskCreate, TaskResponse
├── routers/
│   ├── __init__.py
│   ├── auth.py        # /auth/register, /auth/login, /auth/me
│   └── task.py        # /tasks CRUD (POST, GET, GET by ID, PUT, DELETE)
├── requirements.txt   # Installed packages
└── try.py             # Your Python scratch file
```

---

## 3. How to Run

```powershell
# 1. Activate virtual environment
.\env\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the server
uvicorn main:app --reload

# 4. Open Swagger UI
# http://127.0.0.1:8000/docs
```

---

## 4. Step-by-Step Live Demo Script (Teaching Newbies)

Follow this order in class. Each step builds directly on the previous one.

### Step 1: Review Setup & Open `/docs` (5 min)
- Explain: **Client -> HTTP Request -> Uvicorn (ASGI) -> FastAPI -> Python Function -> JSON Response**.
- Show `main.py`: `FastAPI(title=..., description=..., version=...)`.
- Run `uvicorn main:app --reload` and open `http://127.0.0.1:8000/docs` and `/redoc`.

### Step 2: Connect Database (`database.py`, 10 min)
- Show the 4 building blocks:
  1. `DATABASE_URL = "sqlite:///./tasks.db"` *(mention PostgreSQL uses the same code with a different URL)*.
  2. `engine = create_engine(...)` — manages DB connections.
  3. `SessionLocal = sessionmaker(...)` — creates a session per request.
  4. `class Base(DeclarativeBase)` — parent class for all tables.
- Explain **`get_db()` with `yield`** (Dependency Injection):
  - Code before `yield`: **setup** (open DB session).
  - Code after `finally`: **cleanup** (always close session even if an error happens).

### Step 3: Create ORM Models (`models.py`, 10 min)
- Compare your Day 1 README table sketch (`students` / `dpt`) to `User` & `Task`.
- Point out SQLAlchemy 2.x syntax: `Mapped[...]` and `mapped_column(...)`.
- Highlight constraints students know from SQL:
  - `primary_key=True` (unique + not null)
  - `unique=True` (`username`, `email`)
  - `nullable=False` vs `nullable=True` (`description`)
  - `default=False` / `default=3`
  - `ForeignKey("users.id")` (One-to-Many: 1 `User` -> many `Tasks`)
- Briefly mention on the whiteboard: **1:1** (`User`–`Profile`), **1:N** (`User`–`Task`), **M:N** (`Task`–`Tag` using a link table).

### Step 4: Upgrade Pydantic Schemas (`schemas/user.py` & `schemas/task.py`, 10 min)
- Explain **ORM Model (DB table)** vs **Pydantic Schema (API input/output)**.
- Show:
  - `TaskBase` inheritance -> `TaskCreate`, `TaskResponse` (avoids duplicate code).
  - `Field(min_length=..., ge=1, le=5)` + `@field_validator("title")` (reject blank spaces).
  - `EmailStr` on `UserCreate`.
  - `ConfigDict(from_attributes=True)` so Pydantic can convert SQLAlchemy objects directly.
  - **Security lesson:** `UserResponse` omits `hashed_password` so secrets never leak!

### Step 5: Add Simple Auth & Dependency Injection (`auth.py`, 10 min)
- Explain the difference:
  - **Authentication (401):** *"Who are you?"* (verify password -> issue JWT token).
  - **Authorization (403):** *"Are you allowed to touch this task?"* (check `task.owner_id == current_user.id`).
- Walk through the 4 functions in `auth.py`:
  1. `hash_password()` / `verify_password()` (never store plain passwords!).
  2. `create_access_token()` (signs JWT with `user_id` + expiry).
  3. `oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")` (adds the **Authorize** lock icon in `/docs`).
  4. `get_current_user(token=Depends(oauth2_scheme), db=Depends(get_db))` — **chained Dependency Injection!**

### Step 6: Build Auth Router (`routers/auth.py`, 10 min)
- `POST /auth/register`: saves user, catches `IntegrityError` -> `db.rollback()` -> returns `409 Conflict` if duplicate.
- `POST /auth/login`: uses `OAuth2PasswordRequestForm = Depends()` (form data!), returns JWT Bearer token or `401`.
- `GET /auth/me`: one line! Uses `current_user: User = Depends(get_current_user)`.

### Step 7: Connect Task Router to DB + Auth (`routers/task.py`, 15 min)
- Replace Day 1 hardcoded dicts with real DB CRUD:
  - `POST /tasks/` -> `201 Created` (`db.add`, `db.commit`, `db.refresh`)
  - `GET /tasks/` -> filtering (`completed`, `priority`), search (`search`), pagination (`skip`, `limit`)
  - `GET /tasks/{task_id}` -> `Path(..., ge=1)`, `404` if missing, `403` if wrong owner
  - `PUT /tasks/{task_id}` -> update task fields (`task_data.model_dump()`)
  - `DELETE /tasks/{task_id}` -> `204 No Content` (`db.delete`, `db.commit`)

### Step 8: Wire Up `main.py` & Live Demo in `/docs` (10 min)
- Show `lifespan` calling `Base.metadata.create_all(bind=engine)` on startup.
- Show `app.include_router(auth_router)` and `app.include_router(task_router)`.
- **Live test sequence in `/docs`:**
  1. Call `GET /tasks/` **without logging in** -> show `401 Unauthorized`.
  2. Call `POST /auth/register` (Alice) -> show `201` (and point out `hashed_password` is NOT returned!).
  3. Call `POST /auth/register` (Alice again) -> show `409 Conflict`.
  4. Click **Authorize** -> log in as Alice -> call `GET /auth/me` -> show `200`.
  5. Call `POST /tasks/` with `priority: 99` -> show `422 Validation Error`.
  6. Call `POST /tasks/` with valid data -> show `201`.
  7. Call `GET /tasks/?completed=false&search=fastapi` -> show filtering.
  8. Call `PUT /tasks/1` with updated fields (e.g., `"completed": true`) -> show update.
  9. Register **Bob**, authorize as Bob, try `GET /tasks/1` -> show `403 Forbidden`!
  10. Switch back to **Alice**, call `DELETE /tasks/1` -> show `204 No Content`.

---

## 5. Quick Cheat Sheets (Theory Syllabus Topics)

### HTTP Methods & Status Codes
| Method | Action | Idempotent? | Typical Success |
|---|---|---|---|
| `GET` | Read | Yes | `200 OK` |
| `POST` | Create | No | `201 Created` |
| `PUT` | Replace all fields | Yes | `200 OK` |
| `PATCH` | Update some fields | Not always | `200 OK` |
| `DELETE` | Delete | Yes | `204 No Content` |

- `400` Bad Request | `401` Not logged in | `403` Logged in, not allowed | `404` Not found | `409` Duplicate/conflict | `422` Validation error | `500` Server bug

### Stack Relationships
- **FastAPI** = **Starlette** (web routing, ASGI) + **Pydantic** (validation, JSON conversion, OpenAPI docs).
- **Uvicorn** = ASGI server that runs your `app` object (`uvicorn main:app`).

### Remaining Theory Topics to Mention Briefly in Class
- **Other Request Inputs:** `Header(...)` (API keys, metadata), `Cookie(...)` (browser session/prefs), `Form(...)` (HTML forms, used inside `OAuth2PasswordRequestForm`), `File(...)` / `UploadFile` (file uploads).
- **Sync vs Async SQLAlchemy:** Here we use simple sync `Session` (best for beginners; FastAPI runs `def` routes in a threadpool). For high-traffic apps, you can switch later to `AsyncSession` + `async def`.
- **SQL vs ORM:** ORM writes Python (`select(Task).where(...)`), and SQLAlchemy turns it into safe parameterized SQL (`SELECT * FROM tasks WHERE ...`).
- **Testing Tip (`dependency_overrides`):** In tests, `app.dependency_overrides[get_db] = test_get_db` swaps SQLite for a temporary test database without changing your routes.
- **Pydantic v2 Methods:** `model_dump()`, `model_dump(exclude_unset=True)`, `model_dump_json()`, `model_validate(orm_obj)`.
