from fastapi import FastAPI
from enum import Enum

app = FastAPI()


# Predefine Values
# Define an ENUM class with allowed product categores
# class ProductCategory(str, Enum):
#     books = "books"
#     mobile = "mobile"
#     computers = "computers"
#     electronics = "electronics"


# ## Use the Enum as the type for path parameter
# @app.get("/product/{category}")
# async def get_product(category: ProductCategory):
#     return {"responce" : "Product Fetched", "category": category}



### Working with Python enumerations

class ProductCategory(str, Enum):
    books = "books"
    mobile = "mobile"
    computers = "computers"
    electronics = "electronics"


## Use the Enum as the type for path parameter
@app.get("/product/{category}")
async def get_product(category: ProductCategory):
    if category == ProductCategory.books:
        return{"category": category, "massage" : "Books are awesome! "}
    elif category.value == "computers":
        return{"category": category, "massage" :"computers are cool! " }
    elif category.value == "mobile":
        return {"category": category, "massage" : "mobies are best! "}
    elif category.value == "electronics":
        return {"category": category, "massage" : "gadgets are bets! "}
    else:
        return{"category": category, "massage" : "Unknown category"}