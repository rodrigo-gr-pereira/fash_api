from fastapi import FastAPI

from controllers.post import router as post_router  

app = FastAPI()
app.include_router(post_router)

"""
class Foo(BaseModel):
    bar: str


@app.post("/foobar/", response_model=Foo)
def foobar() -> dict[str, str]:
    return {"bar": "foot", "message": "Hello, World!"}   
"""

