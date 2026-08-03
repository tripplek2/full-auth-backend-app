from server.app import create_app
from server.extensions import db
from server.models import User, Task
from datetime import date

app = create_app()

with app.app_context():

    # Clear existing data
    Task.query.delete()
    User.query.delete()

    # Create users
    user1 = User(
        username="kelvin",
        email="kelvin@example.com",
    )
    user1.password = "password123"

    user2 = User(
        username="alice",
        email="alice@example.com",
    )
    user2.password = "password123"

    db.session.add_all([user1, user2])
    db.session.commit()

    # Create tasks
    tasks = [
        Task(
            title="Finish Flask API",
            description="Complete CRUD endpoints",
            status="Pending",
            priority="High",
            due_date=date(2026, 8, 10),
            user_id=user1.id,
        ),
        Task(
            title="Write README",
            description="Document the project",
            status="In Progress",
            priority="Medium",
            due_date=date(2026, 8, 12),
            user_id=user1.id,
        ),
        Task(
            title="Deploy Project",
            description="Prepare for submission",
            status="Completed",
            priority="Low",
            due_date=date(2026, 8, 15),
            user_id=user2.id,
        ),
    ]

    db.session.add_all(tasks)
    db.session.commit()

    print("Database seeded successfully!")