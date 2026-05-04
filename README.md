# configurar o alembic 
 inicie o alembic 


  no terminal: 
    python -m alembic init migrations 

 # Edite o arquivo alembic.init na linha 89 e deixe assim:
 sqlalchemy.url = 


# depois edite o ar arquivo migrations/env.py


# rodar o alembic - criar uma migrations 
bash

python -m alembic revision --autogenerate -m "Criar tabela usuarios"

# aplique a migrations 
bash
python -m alembic upgrade head


