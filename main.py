from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()


class Product(BaseModel):
    name: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    quantity: int = Field(..., ge=0)


products = {
    1: {
        "name": "Laptop Dell",
        "category": "Laptop",
        "price": 20000000,
        "quantity": 10,
    },
    2: {
        "name": "iPhone 15",
        "category": "Phone",
        "price": 25000000,
        "quantity": 15,
    },
    3: {
        "name": "Chuột Logitech",
        "category": "Accessory",
        "price": 500000,
        "quantity": 50,
    },
}

next_id = 4


# API 1: Lấy tất cả sản phẩm
@app.get("/products")
def get_products():
    result = []

    for product_id, product in products.items():
        data = {"id": product_id}
        data.update(product)
        result.append(data)

    return {
        "message": "Lấy danh sách sản phẩm thành công",
        "data": result,
    }


# API 2: Lấy chi tiết sản phẩm
@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sản phẩm",
        )

    data = {"id": product_id}
    data.update(products[product_id])

    return {
        "message": "Lấy chi tiết sản phẩm thành công",
        "data": data,
    }


# API 3: Thêm sản phẩm
@app.post("/products", status_code=status.HTTP_201_CREATED)
def add_product(product: Product):
    global next_id

    products[next_id] = product.model_dump()

    data = {"id": next_id}
    data.update(products[next_id])

    next_id += 1

    return {
        "message": "Thêm sản phẩm thành công",
        "data": data,
    }


# API 4: Cập nhật sản phẩm
@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):
    if product_id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sản phẩm",
        )

    products[product_id] = product.model_dump()

    data = {"id": product_id}
    data.update(products[product_id])

    return {
        "message": "Cập nhật sản phẩm thành công",
        "data": data,
    }


# API 5: Xóa sản phẩm
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sản phẩm",
        )

    del products[product_id]

    return {
        "message": "Xóa sản phẩm thành công",
    }


# API 6: Tìm kiếm theo tên hoặc danh mục
@app.get("/products/search")
def search_product(keyword: str):
    result = []

    for product_id, product in products.items():
        if (
            keyword.lower() in product["name"].lower()
            or keyword.lower() in product["category"].lower()
        ):
            data = {"id": product_id}
            data.update(product)
            result.append(data)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sản phẩm",
        )

    return {
        "message": "Tìm kiếm sản phẩm thành công",
        "data": result,
    }


# API 7: Lọc theo khoảng giá
@app.get("/products/filter")
def filter_product(min_price: float, max_price: float):
    result = []

    for product_id, product in products.items():
        if min_price <= product["price"] <= max_price:
            data = {"id": product_id}
            data.update(product)
            result.append(data)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sản phẩm phù hợp",
        )

    return {
        "message": "Lọc sản phẩm thành công",
        "data": result,
    }
