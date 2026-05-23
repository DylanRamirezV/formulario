from urllib.parse import quote
from pathlib import Path

from fastapi import FastAPI, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html",)


@app.post("/login")
async def entrar(request: Request, user: str = Form(...), password: str = Form(...)):
    if password != "1234":
        return templates.TemplateResponse(request,
            "login.html",
            {
                "request": request,
                "error": "El usuario o contraseña son incorrectos.",
            },
        )

    return RedirectResponse(url=f"/saludo?user={quote(user)}", status_code=303)


@app.get("/saludo", response_class=HTMLResponse)
async def saludar(request: Request, user: str = "Usuario"):
    return templates.TemplateResponse(request,"base.html",
        {
            "request": request,
            "user": user,
        },
    )
