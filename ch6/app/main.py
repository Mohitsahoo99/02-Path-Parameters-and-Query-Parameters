from fastapi import FastAPI

app = FastAPI()


## Parameter with Type


## Without Parameter

# @app.get("/product/{product_id}")
# async def get_product(product_id):
#     return {"reponce" : "Singel data fetch", "product_id": product_id}



### define type as int

# @app.get("/product/{product_id}")
# async def get_product(product_id:int):
#     return {"reponce" : "Singel data fetch", "product_id": product_id}




## define type as string


@app.get("/product/{product_title}")
async def get_product(product_title: str):
    return {"reponce" : "Singel data fetch", "product_title": product_title}