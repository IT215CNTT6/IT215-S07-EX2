from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        print("Order not found!") 
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        return {"error": "Trạng thái không hợp lệ"} 
        
    if order:
        order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}







# Khi dữ liệu gửi lên PUT /orders/999/status với status = "SHIPPING"
# Kết quả hiện tại (Mã HTTP + Body)
HTTP 200 OK
{"statusCode":200,"message":"Cập nhật thành công","data":null}
# Kết quả đúng mong muốn
HTTP 404 Not Found
{"detail":"Order not found"}
# Lỗi phát hiện 
# Khi không tìm thấy order_id, chương trình chỉ print("Order not found!") mà không dừng xử lý bằng raise HTTPException(status_code=404, ...), khiến API vẫn trả về 200 OK, vi phạm chuẩn RESTful.


# Khi dữ liệu gửi lên PUT /orders/1/status với status = "TRONG_SANG"
# Kết quả hiện tại ( Mã HTTP+ Body)
HTTP 200 OK
{"error":"Trạng thái không hợp lệ"}
# Kết quả đúng mong muốn
HTTP 400 Bad Request
{"detail":"Trạng thái không hợp lệ"}
# Lỗi phát hiện 
API xử lý lỗi bằng return {"error": ...} thay vì raise HTTPException(status_code=400, ...), nên vẫn trả về 200 OK. Ngoài ra, danh sách trạng thái hợp lệ được viết trực tiếp trong code (Magic Number/Magic Value) thay vì khai báo dưới dạng hằng số hoặc Enum, gây khó bảo trì và dễ phát sinh lỗi.



