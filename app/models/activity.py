from app.database import db
from datetime import datetime

class Activity(db.Model):
    __tablename__ = 'activities'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    city_id = db.Column(db.Integer, db.ForeignKey('cities.id'), nullable=False)
    name = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(50), nullable=True)
    rating = db.Column(db.Integer, nullable=True) # 1-5
    price_range = db.Column(db.String(10), nullable=True) # ₺/₺₺/₺₺₺
    note = db.Column(db.Text, nullable=True)
    image_filename = db.Column(db.String(250), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship('User', backref=db.backref('activities', lazy=True))

    def __repr__(self):
        return f"<Activity {self.name}>"
