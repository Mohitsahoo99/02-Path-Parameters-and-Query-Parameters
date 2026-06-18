from fastapi import FastAPI

app = FastAPI()



## Singal Query Parameter
@app.get("/product")
async def product(category:str):
    return {"status": "ok", "category": category}



## multipal query parameter

@app.get("/product")
async def product(category:str, limit:int):
    return {"status": "ok", "category": category, "Limit": limit}





## Defaut query parameter

@app.get("/product")
async def product(category:str, limit:int=10):
    return {"status": "ok", "category": category, "Limit": limit}


## Optional query parameter

@app.get("/product")
async def product(limit:int,category:str | None=None):
    return {"status": "ok", "category": category, "Limit": limit}


## Path and Query parameter

@app.get("/product/{year}")
async def product(year:str, category:str):
    return {"status": "ok","year": year, "category": category}


