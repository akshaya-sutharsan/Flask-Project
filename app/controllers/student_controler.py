from flask import jsonify, request
from datetime import datetime
from sqlalchemy.exc import OperationalError

from app import db
from app.models.student_model import Student, Course


# ---------------- HOME ----------------

def home():
    return "Flask CRUD API Running Successfully"


# ---------------- CREATE STUDENT ----------------

def create_student():

    try:

        data = request.get_json()

        if not data:
            return jsonify({"error": "No data provided"}), 400

        full_name = data.get("full_name")
        email = data.get("email")
        age = data.get("age")
        cgpa = data.get("cgpa", 0.0)
        joined_date = data.get("joined_date")

        if not full_name:
            return jsonify({"error": "Full name is required"}), 400

        if not email:
            return jsonify({"error": "Email is required"}), 400

        existing_email = Student.query.filter_by(email=email).first()

        if existing_email:
            return jsonify({"error": "Email already exists"}), 400

        if age is None or age <= 0:
            return jsonify({"error": "Valid age is required"}), 400

        if not joined_date:
            return jsonify({"error": "Joined date is required"}), 400

        student = Student(
            full_name=full_name,
            email=email,
            age=age,
            cgpa=cgpa,
            joined_date=datetime.strptime(joined_date, "%Y-%m-%d")
        )

        db.session.add(student)
        db.session.commit()

        return jsonify({
            "message": "Student created successfully"
        }), 201

    except OperationalError:
        return jsonify({
            "error": "Database connection failed"
        }), 500

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- GET ALL STUDENTS ----------------

def get_students():

    try:

        students = Student.query.all()

        all_students = []

        for student in students:

            all_students.append({
                "id": student.id,
                "full_name": student.full_name,
                "email": student.email,
                "age": student.age,
                "cgpa": student.cgpa,
                "is_active": student.is_active,
                "joined_date": str(student.joined_date),
                "created_at": str(student.created_at)
            })

        return jsonify(all_students)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- GET ONE STUDENT ----------------

def get_student(id):

    try:

        student = Student.query.get(id)

        if not student:
            return jsonify({
                "error": "Student not found"
            }), 404

        return jsonify({
            "id": student.id,
            "full_name": student.full_name,
            "email": student.email,
            "age": student.age,
            "cgpa": student.cgpa,
            "is_active": student.is_active,
            "joined_date": str(student.joined_date),
            "created_at": str(student.created_at)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- UPDATE STUDENT ----------------

def update_student(id):

    try:

        student = Student.query.get(id)

        if not student:
            return jsonify({
                "error": "Student not found"
            }), 404

        data = request.get_json()

        if not data:
            return jsonify({
                "error": "No data provided"
            }), 400

        full_name = data.get("full_name")
        email = data.get("email")
        age = data.get("age")
        cgpa = data.get("cgpa")
        joined_date = data.get("joined_date")

        if email:

            existing_email = Student.query.filter_by(email=email).first()

            if existing_email and existing_email.id != student.id:
                return jsonify({
                    "error": "Email already exists"
                }), 400

            student.email = email

        if full_name:
            student.full_name = full_name

        if age is not None:
            student.age = age

        if cgpa is not None:
            student.cgpa = cgpa

        if joined_date:
            student.joined_date = datetime.strptime(
                joined_date,
                "%Y-%m-%d"
            )

        db.session.commit()

        return jsonify({
            "message": "Student updated successfully"
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- DELETE STUDENT ----------------

def delete_student(id):

    try:

        student = Student.query.get(id)

        if not student:
            return jsonify({
                "error": "Student not found"
            }), 404

        db.session.delete(student)
        db.session.commit()

        return jsonify({
            "message": "Student deleted successfully"
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500