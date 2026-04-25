from app.database import db
from datetime import datetime


class TimeCapsule(db.Model):
    __tablename__ = 'time_capsules'

    id           = db.Column(db.Integer, primary_key=True)
    user_id      = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    city_id      = db.Column(db.Integer, db.ForeignKey('cities.id'), nullable=True)

    title        = db.Column(db.String(200), nullable=False)
    message      = db.Column(db.Text, nullable=False)          # Kapsül mesajı (kilit açılana dek gizli)
    image_filename = db.Column(db.String(250), nullable=True)  # İsteğe bağlı fotoğraf
    mood         = db.Column(db.String(30), nullable=True)     # Duygu etiketi: happy, nostalgic, vb.

    created_at   = db.Column(db.DateTime, default=datetime.utcnow)
    unlock_at    = db.Column(db.DateTime, nullable=False)       # Kilid açılma tarihi
    opened_at    = db.Column(db.DateTime, nullable=True)        # İlk açılma tarihi (NULL = henüz açılmadı)

    # İlişkiler
    user = db.relationship('User', backref=db.backref('capsules', lazy=True))
    city = db.relationship('City', backref=db.backref('capsules', lazy=True))

    @property
    def is_unlocked(self):
        """Kapsülün kilidi açık mı?"""
        return datetime.utcnow() >= self.unlock_at

    @property
    def days_remaining(self):
        """Kalan gün sayısı (kilidi açıksa 0)."""
        delta = self.unlock_at - datetime.utcnow()
        return max(0, delta.days)

    @property
    def progress_percent(self):
        """Oluşturma → Kilit açılma arasındaki ilerleme yüzdesi (0-100)."""
        total   = (self.unlock_at - self.created_at).total_seconds()
        elapsed = (datetime.utcnow() - self.created_at).total_seconds()
        if total <= 0:
            return 100
        return min(100, max(0, int((elapsed / total) * 100)))

    def to_dict(self):
        return {
            'id':             self.id,
            'title':          self.title,
            'mood':           self.mood,
            'city':           self.city.name if self.city else None,
            'city_slug':      self.city.slug  if self.city else None,
            'created_at':     self.created_at.isoformat(),
            'unlock_at':      self.unlock_at.isoformat(),
            'is_unlocked':    self.is_unlocked,
            'days_remaining': self.days_remaining,
            'progress_percent': self.progress_percent,
            'has_image':      bool(self.image_filename),
        }

    def __repr__(self):
        return f'<TimeCapsule {self.title!r} unlock={self.unlock_at}>'
