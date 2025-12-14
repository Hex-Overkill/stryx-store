from app import db, User, app
from werkzeug.security import generate_password_hash

with app.app_context():
    admin = User(
        username="psykii",
        password=generate_password_hash("31210151"),
        is_admin=True
    )
    db.session.add(admin)
    db.session.commit()
