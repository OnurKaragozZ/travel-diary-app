from app.database import db
from datetime import datetime

class City(db.Model):
    __tablename__ = 'cities'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    region = db.Column(db.String(50), nullable=True) # Marmara, Ege, vb.
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships are global, but filtered in app logic
    places = db.relationship('Place', backref='city', lazy=True, cascade="all, delete-orphan")
    activities = db.relationship('Activity', backref='city', lazy=True, cascade="all, delete-orphan")
    plans = db.relationship('Plan', backref='city', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<City {self.name}>"

    def to_dict(self, user_id=None):
        # Filter data by user if provided
        user_places = [p for p in self.places if p.user_id == user_id] if user_id else []
        user_activities = [a for a in self.activities if a.user_id == user_id] if user_id else []
        user_plans = [p for p in self.plans if p.user_id == user_id] if user_id else []
        
        visited = len(user_places) > 0 or len(user_activities) > 0
        
        # Determine first visit date
        dates = [p.visited_at for p in user_places if p.visited_at] + \
                [a.created_at for a in user_activities if a.created_at]
        first_visited_at = min(dates).isoformat() if dates else None

        return {
            'id': self.id,
            'name': self.name,
            'slug': self.slug,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'visited': visited,
            'first_visited_at': first_visited_at,
            'highlights': [p.name for p in user_places[:3]] + [a.name for a in user_activities[:3]],
            'plans': [p.to_dict() for p in user_plans]
        }
