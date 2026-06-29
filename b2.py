# sửa: đổi đường dẫn từ student thành students để tránh lỗi 404 và đúng chuẩn RESTful API khi lấy danh sách
# đồng thời, đổi tên hàm thành get_all_students cho rõ nghĩa nghiệp vụ và sửa dòng return thành return students để trả về toàn bộ danh sách sinh viên cho Frontend thay vì chỉ trả về một phần tử đầu tiên
from fastapi import FastAPI
app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_all_students():
    return students