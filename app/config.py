import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    HOST = os.getenv("HOST")
    USER = os.getenv("USER")
    PASSWORD = os.getenv("PASSWORD")
    PORT = os.getenv("PORT")
    DATABASE = os.getenv("DATABASE")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False