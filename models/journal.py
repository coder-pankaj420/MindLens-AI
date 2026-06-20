from models.user import db

from datetime import datetime


class Journal(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    content = db.Column(
        db.Text,
        nullable=False
    )

    emotion = db.Column(
        db.String(50)
    )

    confidence = db.Column(
        db.Float
    )

    risk_level = db.Column(
        db.String(50)
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    ai_insight = db.Column(
        db.Text
    )

    ai_recommendation = db.Column(
        db.Text
    )

    def __repr__(self):

        return f"<Journal {self.id}>"