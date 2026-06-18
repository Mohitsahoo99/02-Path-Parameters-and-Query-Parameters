from fastapi import FastAPI


app = FastAPI()

## Order matters --> if their is a static addrese you have to put it above dynamic otherwise its not called

@app.get("/product/mohit")

def get_product():
    return{"responce : single data fetched"}


@app.get("/product/{product_id}")
def get_product(product_id: str):
    return {"responce" : "single data fetched", "product_id" : product_id}


