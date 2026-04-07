from datetime import datetime
from typing import Annotated

from fastapi import Cookie, Header, Response, status, APIRouter
from openai import BaseModel

from schemas.post import PostIn
from views.post import PostOut


router = APIRouter()

fake_db = [
    {"title": "Criando uma aplicação com FastAPI", "date": datetime.now(), "published": True},
    {"title": "Inicializando uma app Starlett", "date": datetime.now(), "published": True},
    {"title": "Criando uma aplicação com Flash", "date": datetime.now(), "published": True},
    {"title": "Inicializando uma app Django", "date": datetime.now(), "published": True},
]

@router.post("/posts", status_code=status.HTTP_201_CREATED, response_model=PostOut)
def create_post(post: PostIn):
    fake_db.append(post.model_dump())
    return post

@router.get("/posts/", response_model=list[PostOut])
def read_posts(
    response: Response,
    published: bool,
    limit: int,
    skip: int = 0,
    ads_id: Annotated[str | None, Cookie()] = None,
    user_agent: Annotated[str | None, Header()] = None,
    ): #skip: int  = 0 e limit: int = 10 são parâmetros de consulta (query parameters) que permitem controlar a paginação dos resultados. O parâmetro skip indica quantos itens devem ser ignorados antes de começar a retornar os resultados, enquanto o parâmetro limit define o número máximo de itens a serem retornados. Ambos os parâmetros têm valores padrão, o que significa que se eles não forem fornecidos na requisição, skip será 0 e limit será 10.
    
    response.set_cookie(key="ads_id", value="123456789") #Essa linha de código define um cookie na resposta HTTP com a chave "ads_id" e o valor "123456789". Isso significa que quando o cliente receber essa resposta, ele armazenará esse cookie em seu navegador. O cookie pode ser usado para identificar o cliente em futuras requisições ou para armazenar informações específicas relacionadas ao cliente.   
    print(f"Cookie: {ads_id}") #ads_id: Annotated[str | None, Cookie()] é uma anotação de tipo que indica que o parâmetro ads_id é do tipo string ou None e que seu valor deve ser obtido a partir de um cookie na requisição. O uso de Annotated permite adicionar metadados ao tipo, neste caso, indicando que o valor deve ser extraído de um cookie. Se o cookie não estiver presente na requisição, ads_id será None.
    print(f"User-Agent: {user_agent}") #user_agent: Annotated[str | None, Cookie()] é uma anotação de tipo que indica que o parâmetro user_agent é do tipo string ou None e que seu valor deve ser obtido a partir de um cookie na requisição. O uso de Annotated permite adicionar metadados ao tipo, neste caso, indicando que o valor deve ser extraído de um cookie. Se o cookie não estiver presente na requisição, user_agent será None.
    return [post for post in fake_db[skip : skip + limit] if post["published"] is published] #Essa função é um endpoint daAPI que responde a requisições GET para o caminho "/posts". Quando essa rota é acessada, a função read_posts() é executada e retorna um dicionário contendo uma chave "posts" com o valor sendo a lista fake_db. A lista fake_db é uma coleção de dicionários, onde cada dicionário representa um post com um título e uma data.
#A função read_posts() aceita três parâmetros de consulta: skip, limit e published. O parâmetro skip é usado para pular um número específico de itens na lista fake_db, enquanto o parâmetro limit define o número máximo de itens a serem retornados. O parâmetro published é um booleano que indica se apenas os posts publicados devem ser retornados. A função retorna uma lista de posts filtrada com base nesses parâmetros.
@router.get("/")
def read_root():
    return {"Hello": "World!!!!!!!"}

@router.get("/posts/{framework}", response_model=PostOut)
def read_framework_posts(framework: str): #framework: str é uma anotação de tipo que indica que o parâmetro framework deve ser do tipo string. Isso ajuda a melhorar a legibilidade do código e pode ser útil para ferramentas de análise estática, mas não é obrigatório para o funcionamento do código.
    return    { 
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now()},
            {"title": f"Inicializando uma app {framework}", "date": datetime.now()},
        ]
    }
    