from fastapi import FastAPI
from pydantic import BaseModel
import json
from pathlib import Path

app = FastAPI()

DATA_FILE = Path("courses.json")


class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


def read_courses():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def write_courses(courses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)


@app.get("/")
def root():
    return {"message": "FastAPI Course Records Server"}


@app.get("/courses")
def get_courses():
    courses = read_courses()
    return courses


@app.post("/courses")
def add_course(course: Course):
    courses = read_courses()
    courses.append(course.dict())
    write_courses(courses)

    return {
        "message": "course added successfully",
        "added_course": course
    }