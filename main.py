from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates 
from sqlalchemy.orm import Session
from database import  get_db, Usuarios


# Rodar o codigo 
# python -m uvicorn main:app --reload

app = FastAPI(title="sistema de login")


templates = Jinja2Templates(directory="templates")


#Sistema com SSR (GET - POST)
#Rota de cadastro 

@app.get("/cadastro")
def tela_cadastro(request: Request):
    return templates.TemplateResponse(
        request,
        "cadastro.html",
        {"request": request}

    )

@app.get("login")
def  tela_login(request: Request):
    return templates.TemplateResponse(
        request,
        "login.html",
        {"request": request}

    )

# Rota para criar um usuario - cadastrar um usuario 

# Rota (post)

@app.post("/cadastro")
def cadastrar_usuario(
    request: Request,
    email: str = Form(...),
    senha: str = Form(...),
    db: Session = Depends(get_db)

):
    user_existente = db.query(Usuarios).filter_by(email=email).first()
    #user_existente = db.query(Usuarios).filter_by (Usuarios.email).first()

    if user_existente:
     return templates.TemplateResponse(
        request,
        "cadastro.html",
        {"request": request, "erro":"Email ja cadastrado"}

     )
    
    novo_usuario = Usuarios(email=email, senha=senha)
    db.add(novo_usuario)
    db.commit()

    

# Rota de login - post

@app.post("/login")
def fazer_login(
   request: Request,
    email: str = Form(...),
    senha: str = Form(...),
    db: Session = Depends(get_db)
):
   #Validar o email e senha 
   user_existente = db.query(Usuarios).filter(Usuarios.email==email).filter(Usuarios.senha==senha).first()

   if user_existente is None:
      return templates.TemplateResponse(
         request,
         "login.html",
         {"request": request, "erro": "email ou senha invalidos."}

      )
   
   response = RedirectResponse(url="/home", status_code=303)

   #Criando um cookie simples 
   response.set_cookie(
      key="usuario_id",
      value = str(user_existente.id)

    
   )

   return response


# Rota protegida 
@app.get("/home")
def tela_inicial(
   request: Request,
   db: Session = Depends(get_db)

):
   
   usuario_id = request.cookies.get("usuario_id")

   if usuario_id is None:
      return RedirectResponse(url="/login", status_code=303)
   
   usuario = db.query(Usuarios).get(int(usuario_id))
   
   return templates.TemplateResponse(
        request,
        "home.html",
        {"request": request, "usuario": usuario}
      )
   