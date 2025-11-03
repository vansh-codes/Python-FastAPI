# 🧩 FastAPI Learning TODOs

A structured checklist to learn FastAPI step by step — from basics to real-world backend skills.

---

## 🗂️ 1. API Routing & Structure
- [ ] Learn `APIRouter` for modular route management  
- [ ] Use route prefixes (e.g., `/items`, `/users`)  
- [ ] Add tags for grouping endpoints in Swagger  
- [ ] Import and include routers in `main.py`  

---

## ⚙️ 2. Status Codes & Responses
- [ ] Use the `status` module for clean status codes  
- [ ] Return appropriate HTTP codes for each action (200, 201, 404, etc.)  
- [ ] Set `status_code` in route decorators  

---

## 🚨 3. Error Handling
- [ ] Learn to raise `HTTPException` with custom details  
- [ ] Handle invalid input, missing data, or auth errors  
- [ ] Create custom exception handlers for global errors  

---

## 📦 4. Request & Response Models
- [ ] Define Pydantic models for input validation  
- [ ] Use `response_model` for clean output data  
- [ ] Explore nested models and field aliasing  
- [ ] Exclude sensitive fields in responses  

---

## 🧠 5. Parameter Validation
- [ ] Use `Path`, `Query`, and `Body` for advanced validation  
- [ ] Add metadata (min_length, max_length, regex, ge/le)  
- [ ] Combine multiple parameter types in routes  

---

## 🧰 6. Dependency Injection
- [ ] Learn how `Depends()` works  
- [ ] Use dependencies for authentication and common logic  
- [ ] Practice function and class-based dependencies  

---

## 💬 7. Custom Responses
- [ ] Return custom response types (`HTMLResponse`, `FileResponse`, etc.)  
- [ ] Customize headers and status codes  
- [ ] Implement redirects where needed  

---

## 🧾 8. Middleware & Hooks
- [ ] Write middleware to log requests and measure response time  
- [ ] Understand how middleware modifies the request/response cycle  
- [ ] Add and configure `CORSMiddleware` for frontend access  

---

## 🧪 9. Testing & Docs
- [ ] Explore built-in Swagger UI (`/docs`) and ReDoc (`/redoc`)  
- [ ] Use `TestClient` for API testing  
- [ ] Write basic tests for CRUD endpoints  

---

<!-- ## 🔮 10. Next Steps (Advanced Topics)
- [ ] Implement in-memory CRUD operations (list/dict)  
- [ ] Integrate SQLite with `SQLModel` or `SQLAlchemy`  
- [ ] Add JWT-based authentication  
- [ ] Organize project using modular folders (e.g., `routers`, `models`, `schemas`)  
- [ ] Learn FastAPI deployment using Docker + Uvicorn + Gunicorn  

--- -->

✅ *Goal:* Build scalable, modular, and production-ready APIs using FastAPI.
