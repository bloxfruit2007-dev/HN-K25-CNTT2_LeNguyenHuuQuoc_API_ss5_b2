from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

courses = [
    {
        "id": 1,
        "name_course": "Cách trờ nên tham vong !"
    },
    {
        "id": 2,
        "name_course": "Python Web"
    },
    {
        "id": 3,
        "name_course": "Ambittion ?"
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int

def check_subject(the_list, student_id:str , course_id:int):
    return any(enroll["student_id"] == student_id and enroll["course_id"] == course_id for enroll in the_list)

def check_the_course_in_the_list(the_list, course_id:int):
    return any(course["id"] == course_id for course in the_list)  

@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    if check_subject(enrollments, enrollment.student_id, enrollment.course_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh viên đã đăng ký môn học này"
        )
    if not check_the_course_in_the_list(courses, enrollment.course_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Không có khóa học nào có mã: {enrollment.course_id} trong danh sách môn học"
        )
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    enrollments.append(new_enrollment)
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }