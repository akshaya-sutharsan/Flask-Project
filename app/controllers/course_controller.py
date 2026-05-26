from flask import jsonify, request
from app import db
from app.models.course_model import Course


# ---------------- CREATE COURSE ----------------

def create_course():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "error": "No data provided"
            }), 400

        course_title = data.get("course_title")
        course_fee = data.get("course_fee")
        duration_months = data.get("duration_months")
        description = data.get("description")

        # VALIDATIONS

        if not course_title:
            return jsonify({
                "error": "Course title is required"
            }), 400

        existing_course = Course.query.filter_by(
            course_title=course_title
        ).first()

        if existing_course:
            return jsonify({
                "error": "Course title already exists"
            }), 400

        if course_fee is None:
            return jsonify({
                "error": "Course fee is required"
            }), 400

        if course_fee <= 0:
            return jsonify({
                "error": "Course fee must be positive"
            }), 400

        if duration_months is None:
            return jsonify({
                "error": "Duration months is required"
            }), 400

        if duration_months <= 0:
            return jsonify({
                "error": "Duration months must be positive"
            }), 400

        # CREATE COURSE

        course = Course(
            course_title=course_title,
            course_fee=course_fee,
            duration_months=duration_months,
            description=description
        )

        db.session.add(course)
        db.session.commit()

        return jsonify({
            "message": "Course created successfully"
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- GET ALL COURSES ----------------

def get_courses():

    try:

        courses = Course.query.all()

        all_courses = []

        for course in courses:

            all_courses.append({
                "id": course.id,
                "course_title": course.course_title,
                "course_fee": course.course_fee,
                "duration_months": course.duration_months,
                "description": course.description,
                "is_available": course.is_available,
                "created_at": str(course.created_at)
            })

        return jsonify(all_courses)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- GET ONE COURSE ----------------

def get_course(id):

    try:

        course = Course.query.get(id)

        if not course:
            return jsonify({
                "error": "Course not found"
            }), 404

        return jsonify({
            "id": course.id,
            "course_title": course.course_title,
            "course_fee": course.course_fee,
            "duration_months": course.duration_months,
            "description": course.description,
            "is_available": course.is_available,
            "created_at": str(course.created_at)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- UPDATE COURSE ----------------

def update_course(id):

    try:

        course = Course.query.get(id)

        if not course:
            return jsonify({
                "error": "Course not found"
            }), 404

        data = request.get_json()

        if not data:
            return jsonify({
                "error": "No data provided"
            }), 400

        course_title = data.get("course_title")
        course_fee = data.get("course_fee")
        duration_months = data.get("duration_months")
        description = data.get("description")

        # VALIDATIONS

        if course_title == "":
            return jsonify({
                "error": "Course title is required"
            }), 400

        if course_fee is not None and course_fee <= 0:
            return jsonify({
                "error": "Course fee must be positive"
            }), 400

        if duration_months is not None and duration_months <= 0:
            return jsonify({
                "error": "Duration months must be positive"
            }), 400

        # UNIQUE TITLE CHECK

        if course_title:

            existing_course = Course.query.filter_by(
                course_title=course_title
            ).first()

            if existing_course and existing_course.id != course.id:
                return jsonify({
                    "error": "Course title already exists"
                }), 400

            course.course_title = course_title

        # UPDATE DATA

        if course_fee is not None:
            course.course_fee = course_fee

        if duration_months is not None:
            course.duration_months = duration_months

        if description is not None:
            course.description = description

        db.session.commit()

        return jsonify({
            "message": "Course updated successfully"
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- DELETE COURSE ----------------

def delete_course(id):

    try:

        course = Course.query.get(id)

        if not course:
            return jsonify({
                "error": "Course not found"
            }), 404

        db.session.delete(course)
        db.session.commit()

        return jsonify({
            "message": "Course deleted successfully"
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500