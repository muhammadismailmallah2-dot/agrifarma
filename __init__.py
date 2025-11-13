from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Import models to register with SQLAlchemy
from .user_model import User
from .post_model import Category, Post, Comment
from .product_model import Product
from .consultant_model import Consultant
