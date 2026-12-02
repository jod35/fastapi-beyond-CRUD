from fastapi import FastAPI, Path, Query, Header, Request, Response
from pydantic import BaseModel, Field
from typing import Annotated

app = FastAPI()


@app.get("/")
def main():
    return {"message": "Hello World"}


# paths or path parameters
@app.get("/greet/{username}")
def greet_user(username: str = Path(max_length=5)):
    return {"message": f"Hello {username}"}


@app.get("/products/{product_id}")
def product_detail(product_id: int = Path(gt=1, lt=1_000_000)):
    return {"product_id": f"{product_id}"}


# query params
# http://ebay.com/items?max_price=100&min_price=20&category=cars


class ProductFilters(BaseModel):
    max_price: int = Field(default=1000, le=1000)
    min_price: int = Field(default=0, gt=0)
    category: str = Field(default="", max_length=12)
    name: str = Field(default="", max_length=12)


@app.get("/products")
def list_products(product_filters: Annotated[ProductFilters, Query()]):
    return {
        "filters": {
            "max_price": product_filters.max_price,
            "min_price": product_filters.min_price,
            "category": product_filters.category,
        }
    }


# request body


class ProductCreate(BaseModel):
    name: str = Field(max_length=25)
    market_price: int = Field(lt=1_000_000)
    category: str = Field(default="")
    description: str = Field(default="")


@app.post("/products")
def create_product(product_data: ProductCreate):
    return {
        "name": product_data.name,
        "market_price": product_data.market_price,
        "category": product_data.category,
        "description": product_data.description,
    }


# request headers and response headers


@app.get("/headers")
def get_headers(request: Request, response: Response) -> dict:
    response.headers['X-MY-CUSTOM-HEADER'] = "MY-VALUE"
    return {
        "request_headers": dict(request.headers),
        "response_headers": dict(response.headers),
    }
