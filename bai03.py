""" 
Input API nhận là student_id, course_id

Output khi thành công trả về giá trị
    Tạo phiếu đăng ký mới
    Trả về HTTP 201 Created cùng thông tin phiếu đăng ký

Output khi thất bại trả về giá trị báo lỗi:
    Không tìm thấy học viên
    Không tìm thấy khóa học
    Học viên đã đăng ký khóa học này
    Khóa học đã đủ sĩ số

2. Đề xuất giải pháp
    Nhận student_id và course_id từ Request Body
    Kiểm tra học viên có tồn tại
    Kiểm tra khóa học có tồn tại
    Kiểm tra học viên đã đăng ký khóa học chưa
    Kiểm tra khóa học còn đủ sĩ số không
    Nếu hợp lệ thì tạo phiếu đăng ký mới và trả về HTTP 201 Created
    
 """

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations", status_code=201)
def create_registration(registration: RegistrationCreate):

    student_exists = False
    for student in students:
        if student["id"] == registration.student_id:
            student_exists = True
            break

    if not student_exists:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy học viên"
        )

    course = None
    for c in courses:
        if c["id"] == registration.course_id:
            course = c
            break

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy khóa học"
        )

    for r in registrations:
        if (r["student_id"] == registration.student_id and r["course_id"] == registration.course_id):
            raise HTTPException(
                status_code=400,
                detail="Học viên đã đăng ký khóa học này"
            )

    count = 0
    for r in registrations:
        if r["course_id"] == registration.course_id:
            count += 1

    if count >= course["capacity"]:
        raise HTTPException(
            status_code=400,
            detail="Khóa học đã đủ sĩ số"
        )

    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }

    registrations.append(new_registration)

    return {
        "message": "Tạo phiếu đăng ký thành công",
        "data": new_registration
    }