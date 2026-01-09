from app import app
from models import db, Todo, Category

# seeding confs
with app.app_context():

    Todo.query.delete()
    Category.query.delete()

    print("Start..........Loading....", end="")

    db.session.add(Category(name="breakfast"))
    db.session.add(Category(name="education"))
    db.session.add(Todo(name="breakfast", description="Cook boiled eggs", category_id=1))
    db.session.add(Todo(name="education", description="Do assignments", category_id=1))
    db.session.add(Todo(name="checkup", description="go to the dentist", category_id=2))

    print("....Done")

    db.session.commit()