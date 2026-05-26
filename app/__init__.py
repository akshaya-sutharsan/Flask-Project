from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()   # 👈 must be OUTSIDE function

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:root123@localhost/student_course_db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)   # 👈 important

    from app.routes.course_route import course_bp
    app.register_blueprint(course_bp)

    return app