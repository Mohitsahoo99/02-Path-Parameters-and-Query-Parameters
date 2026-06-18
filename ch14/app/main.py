from fastapi import FastAPI, Path, Query
from typing import Annotated
# from pydantic import AfterValidator

app = FastAPI()

PRODUCTS = [
{"id": 1, "title": "Ravan Backpack", "price": 109.95,
"description": "Perfect for everyday use and forest walks."},
{"id": 2, "title": "Slim Fit T-Shirts", "price": 22.3,
"description": "Comfortable, slim-fitting casual shirts."},
{"id": 3, "title": "Cotton Jacket", "price": 55.99,
"description": "Great for outdoor activities and gifting."},

]

## Basic Path Parameters
# @app.get("/products/{product_id}")
# async def get_product(product_id: int):
#     for product in PRODUCTS:
#         if product["id"] == product_id:
#             return product
#     return {"Error": "Product not found"}


## Numeric Validation

# @app.get("/products/{product_id}")
# async def get_product(product_id: Annotated[int, Path(ge=1, le=3)]):
#     for product in PRODUCTS:
#         if product["id"] == product_id:
#             return product
#     return {"Error": "Product not found"}


### Adding Metadata with Path

# @app.get("/product")
# async def get_product(
#     product_id:
#     Annotated[
#         int,
#         Path(title="The ID of the Product",description= "This is product id")]):
#         for product in PRODUCTS:
#              if product["id"] == product_id:
#                   return product
#         return {"Error": "Product not found"}




## Combining Path and Query Parameters
@app.get("/product/{product_id}")
async def get_product(
      product_id: Annotated[int, Path(gt=0, le=100)],
      search: Annotated[str | None, Query(maxx_length=20)]=None
):
      for product in PRODUCTS:
            if product["id"] == product_id:
                  if search and search.lower() not in product["title"].lower():
                        return {"Error": "Product does not math search term"}
                  return product
      return {"Error": "Product not found"}