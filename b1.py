"""
-Nguyên nhân trả về lỗi 404 Not Found: Do FastAPI không tìm thấy đường dẫn chính xác là /products/1. Hệ thống đang hiểu đường dẫn bạn khai báo là một chuỗi cố định (hardcoded string), bắt buộc người dùng phải gõ đúng chữ /products/product_id thì mới nhận.
-Dòng code khai báo sai:
@app.get("/products/product_id")
-Vì sao không phải là Path Parameter?: 
Vì bạn đã thiếu cặp dấu ngoặc nhọn {} quanh tên biến. Trong FastAPI, nếu không có {} bao bọc, hệ thống sẽ hiểu đó là một đường dẫn tĩnh (Static Route) chứ không phải là một tham số biến đổi (Dynamic Path Parameter).
-Endpoint đúng cần sửa thành: /products/{product_id}
"""
from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
