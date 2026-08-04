from server.app import create_app
from server.extensions import db
from server.models import User, Task
from datetime import date

app = create_app()

with app.app_context():
    # Clear existing data
    print("Clearing existing data...")
    Task.query.delete()
    User.query.delete()
    db.session.commit()

    # Create users
    print("Creating users...")
    user1 = User(
        username="kelvin",
        email="kelvin@example.com",
    )
    user1.password = "password123"

    user2 = User(
        username="brenda",
        email="brenda@example.com",
    )
    user2.password = "password456"

    user3 = User(
        username="kibet", 
        email="kibet@example.com",
    )
    user3.password = "password789"

    db.session.add_all([user1, user2, user3])
    db.session.commit()

    today = date.today()

    # Create tasks
    print("Creating tasks...")
    tasks = [
        # User 1 (Kelvin) Tasks
        Task(
            title="Finish Flask API",
            description="Complete CRUD endpoints",
            status="completed",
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
            title="Setup Flask Boilerplate",
            description="Initialize app and extension configs",
            status="Completed",
            priority="High",
            due_date=date(2026, 8, 1),
            user_id=user1.id,
        ),

        # User 1 (Brenda) Tasks
        Task(
            title="Deploy Project",
            description="Prepare for submission",
            status="Completed",
            priority="Low",
            due_date=date(2026, 8, 15),
            user_id=user2.id,
        ),
        Task(
            title="Frontend Integration",
            description="Connect login form to backend auth route",
            status="Pending",
            priority="Medium",
            due_date=date(2026, 8, 18),
            user_id=user2.id,
        ),
        # User 3 (Kibet) Tasks
        Task(
            title="Fix CORS Bug",
            description="Allow frontend origin headers",
            status="In Progress",
            priority="Low",
            due_date=date(2026, 8, 8),
            user_id=user3.id,
        ),
        Task(
            title="Optimize DB Queries",
            description="Add database indexes for query performance",
            status="Pending",
            priority="Low",
            due_date=date(2026, 8, 22),
            user_id=user3.id,
        ),

    ]

    db.session.add_all(tasks)
    db.session.commit()

    print("Database seeded successfully!")