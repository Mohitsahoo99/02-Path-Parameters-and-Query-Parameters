from fastapi  import FastAPI

app = FastAPI()


## GET Request
### Read or Fetch All Data

@app.get("/product")  ## create path  
async def all_products():
    return {"response" : "All Products"}




### Read or f\ Fetch Single Data
@app.get("/product{pruduct_id}")  ## create path  
async def single_products(product_id: int):
    return {"response" : "Singel Data Fetched", "Product_id" : product_id}



## POST Request
### Create pr Insert Data

@app.post("/product")  ## create path  
async def create_product(new_product: dict):
    return {"response" : "Product Created", "new product": new_product} ## Post Request 



## PUT Request
### Update Complete Data

@app.put("/product/{prduct_id}")  ## create path  
async def update_products(new_updated_product: dict, product_id: int):
    return {"response" : "Complete Data updated", 'product_id': 
            product_id, "new updated product": new_updated_product}


## Patch Request
### Partial Update Data

@app.patch("/product/{prduct_id}")  ## create path  
async def partial_update_products(new_updated_product: dict, product_id: int):
    return {"response" : "Partial Data updated", 'product_id': 
            product_id, "new updated product": new_updated_product}


## Delete Request
### Delete Data

@app.delete("/product/{prduct_id}")  ## create path  
async def delete_products(product_id: int):
    return {"response" : "Data Deleted", 'product_id': 
            product_id}
