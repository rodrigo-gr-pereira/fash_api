

from datetime import datetime

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World!!!!!!!"}


@app.get("/posts/{framework}")
def read_posts(framework: str): #framework: str é uma anotação de tipo que indica que o parâmetro framework deve ser do tipo string. Isso ajuda a melhorar a legibilidade do código e pode ser útil para ferramentas de análise estática, mas não é obrigatório para o funcionamento do código.
    return {    
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now()},
            {"title": f"Inicializando uma app {framework}", "date": datetime.now()},
        ]
    }