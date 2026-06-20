from models.user import db

from datetime import datetime


class ScreeningResult(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    wellness_score = db.Column(
        db.Integer,
        nullable=False
    )

    risk_level = db.Column(
        db.String(50)
    )

    ai_insight = db.Column(
        db.Text
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):

        return f"<ScreeningResult {self.id}>"