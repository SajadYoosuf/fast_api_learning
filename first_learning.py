from fastapi import FastAPI,Query
from typing import Annotated

app=FastAPI()

@app.get("/items/")
async def read_items(q:str|None=Query(max_length=50,default=None,min_length=5,pattern="^sajad$")):
    results={"items":[{"item_id":"foo"},{"item_id":"Bar"}]}
    if q:
        results.update({"q":q})
    return  results


