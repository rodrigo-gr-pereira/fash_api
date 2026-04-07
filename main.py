

from datetime import datetime

from fastapi import FastAPI

app = FastAPI()

fake_db = [
    {"title": "Criando uma aplicação com FastAPI", "date": datetime.now(), "published": True},
    {"title": "Inicializando uma app Starlett", "date": datetime.now(), "published": True},
    {"title": "Criando uma aplicação com Flash", "date": datetime.now(), "published": True},
    {"title": "Inicializando uma app Django", "date": datetime.now(), "published": True},
]

@app.get("/posts")
def read_posts(published: bool = True, skip: int = 0, limit: int = len(fake_db)): #skip: int  = 0 e limit: int = 10 são parâmetros de consulta (query parameters) que permitem controlar a paginação dos resultados. O parâmetro skip indica quantos itens devem ser ignorados antes de começar a retornar os resultados, enquanto o parâmetro limit define o número máximo de itens a serem retornados. Ambos os parâmetros têm valores padrão, o que significa que se eles não forem fornecidos na requisição, skip será 0 e limit será 10.
    return [post for post in fake_db[skip : skip + limit] if post["published"] is published] #Essa função é um endpoint daAPI que responde a requisições GET para o caminho "/posts". Quando essa rota é acessada, a função read_posts() é executada e retorna um dicionário contendo uma chave "posts" com o valor sendo a lista fake_db. A lista fake_db é uma coleção de dicionários, onde cada dicionário representa um post com um título e uma data.
#A função read_posts() aceita três parâmetros de consulta: skip, limit e published. O parâmetro skip é usado para pular um número específico de itens na lista fake_db, enquanto o parâmetro limit define o número máximo de itens a serem retornados. O parâmetro published é um booleano que indica se apenas os posts publicados devem ser retornados. A função retorna uma lista de posts filtrada com base nesses parâmetros.
@app.get("/")
def read_root():
    return {"Hello": "World!!!!!!!"}


@app.get("/posts/{framework}")
def read_framework_posts(framework: str): #framework: str é uma anotação de tipo que indica que o parâmetro framework deve ser do tipo string. Isso ajuda a melhorar a legibilidade do código e pode ser útil para ferramentas de análise estática, mas não é obrigatório para o funcionamento do código.
    return {    
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now()},
            {"title": f"Inicializando uma app {framework}", "date": datetime.now()},
        ]
    }