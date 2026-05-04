# pip install sqlalchemy alembic fastapi uvicorn python-multipart python-dotenv

from sqlalchemy import Column, Integer , String, create_engine
from sqlalchemy.orm  import sessionmaker, declarative_base
from dotenv import load_dotenv 
import os 

Base = declarative_base()

#tabelas 

class Usuarios(Base):
    __tablename__ = "usuarios"
    

    id = Column(Integer, primary_key=True)
    email = Column(String(100), unique = True, nullable = False)
    senha = Column(String(100), nullable = False)


#carreagar as variaveis de ambiente 
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


engine = create_engine(DATABASE_URL)

Session = sessionmaker(bind=engine, autoflush=False)


# Função para conectar com o banco
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()