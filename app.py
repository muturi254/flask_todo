from flask import Flask, make_response
from flask_migrate import Migrate
from models import db, Todo

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(app, db)

db.init_app(app)


@app.route("/")
def index():
    todos = []

    for todo in Todo.query.all():
        todos.append(todo.to_dict())
    
    body = {
        "count": len(todos),
        "todos": todos
    }
    return make_response(body)

@app.route("/todos/<int:id>")
def todo_by_id(id):
    todo = Todo.query.filter(Todo.id == id).first()

    if todo:
        todo_dict = todo.to_dict()
    else:
        todo_dict = {"message": f"Todo {id} Not Found"}

    return make_response(todo_dict, 200)




if __name__ == "__main__":
    app.run(port=5000, debug=True)