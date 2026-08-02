from server.extensions import db
from server.models.base_model import BaseModel


class Task(BaseModel):
    __tablename__ = "tasks"

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    status = db.Column(
        db.String(30),
        default="Pending",
        nullable=False
    )

    priority = db.Column(
        db.String(20),
        default="Medium",
        nullable=False
    )

    due_date = db.Column(
        db.Date,
        nullable=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    user = db.relationship(
        "User",
        back_populates="tasks"
    )

    def __repr__(self):
        return f"<Task {self.title}>"