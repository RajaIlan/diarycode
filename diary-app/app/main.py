import os
from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from sqlalchemy.orm import Session
from datetime import datetime
from app import models
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Add session middleware
app.add_middleware(SessionMiddleware, secret_key="super-secret-key")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# -------------------------
# SIMPLE HARDCODED USER
# -------------------------
VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"


# -------------------------
# LOGIN PAGE
# -------------------------
@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


# -------------------------
# LOGIN SUBMIT
# -------------------------
@app.post("/login")
def login(request: Request, username: str = Form(...), password: str = Form(...)):
    if username == VALID_USERNAME and password == VALID_PASSWORD:
        request.session["user"] = username
        return RedirectResponse(url="/notes", status_code=302)
    else:
        return templates.TemplateResponse(
            "login.html",
            {"request": request, "error": "Invalid username or password"},
        )


# -------------------------
# LOGOUT
# -------------------------
@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/", status_code=302)


# -------------------------
# NOTES PAGE (Protected)
# -------------------------
@app.get("/notes", response_class=HTMLResponse)
def read_notes(request: Request, db: Session = Depends(get_db)):
    if "user" not in request.session:
        return RedirectResponse(url="/", status_code=302)

    notes = db.query(models.Note).all()
    return templates.TemplateResponse(
        "notes.html", {"request": request, "notes": notes}
    )


# -------------------------
# CREATE NOTE
# -------------------------
@app.post("/create")
def create_note(
    request: Request,
    title: str = Form(...),
    content: str = Form(...),
    db: Session = Depends(get_db),
):
    if "user" not in request.session:
        return RedirectResponse(url="/", status_code=302)

    new_note = models.Note(
        title=title,
        content=content,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.add(new_note)
    db.commit()

    return RedirectResponse(url="/notes", status_code=302)