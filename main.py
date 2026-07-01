from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]


class CourseSchema(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    duration: int = Field(..., gt=0)
    fee: float = Field(..., ge=0)


# Thêm khóa học
@app.post("/courses", status_code=status.HTTP_201_CREATED)
def create_course(course: CourseSchema):
    for item in courses:
        if item["code"] == course.code:
            raise HTTPException(
                status_code=400,
                detail="Course code already exists"
            )

    new_course = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)

    return {
        "message": "Create course successfully",
        "data": new_course
    }


# Danh sách + tìm kiếm + lọc
@app.get("/courses")
def get_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[float] = None,
    max_fee: Optional[float] = None
):
    result = courses

    if keyword:
        result = [
            course for course in result
            if keyword.lower() in course["name"].lower()
            or keyword.lower() in course["code"].lower()
        ]

    if min_fee is not None:
        result = [
            course for course in result
            if course["fee"] >= min_fee
        ]

    if max_fee is not None:
        result = [
            course for course in result
            if course["fee"] <= max_fee
        ]

    return {
        "message": "Get courses successfully",
        "data": result
    }


# Chi tiết khóa học
@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Get course successfully",
                "data": course
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


# Cập nhật khóa học
@app.put("/courses/{course_id}")
def update_course(course_id: int, course_update: CourseSchema):

    for item in courses:
        if item["code"] == course_update.code and item["id"] != course_id:
            raise HTTPException(
                status_code=400,
                detail="Course code already exists"
            )

    for course in courses:
        if course["id"] == course_id:
            course["code"] = course_update.code
            course["name"] = course_update.name
            course["duration"] = course_update.duration
            course["fee"] = course_update.fee

            return {
                "message": "Update successfully",
                "data": course
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


# Xóa khóa học
@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)

            return {
                "message": "Delete successfully",
                "data": course
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )