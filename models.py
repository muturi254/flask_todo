from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy_serializer import SerializerMixin

# configurations
metadata = MetaData()
db = SQLAlchemy(metadata=metadata)

class Todo(db.Model, SerializerMixin):
    __tablename__ = "todos"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable = False)
    description = db.Column(db.String, nullable = False)

    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"))

    category = db.relationship("Category", back_populates = "todos")

    def __repr__(self):
        return f"<Todo {self.id} {self.name}>"
    

class Category(db.Model, SerializerMixin):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable = False)

    todos = db.relationship("Todo", back_populates="category")

    def __repr__(self):
        return f"<Todo {self.id} {self.name}>"
    