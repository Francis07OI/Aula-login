from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates 
from sqlalchemy.orm import Session
from database import  get_db, Usuarios


# Rodar o codigo 
# python -m uvicorn main:app --reload

app = FastAPI(title="sistema de login")
