from app.database import db
from app.models.place import Place
from app.models.activity import Activity
from app.models.city import City
from datetime import datetime
import os

def add_place(user_id, city_id, name, category, rating, note, image_filename=None):
    place = Place(
        user_id=user_id,
        city_id=city_id,
        name=name,
        category=category,
        rating=rating,
        note=note,
        image_filename=image_filename,
        visited_at=datetime.utcnow()
    )
    db.session.add(place)
    db.session.commit()
    return place

def add_activity(user_id, city_id, name, category, rating, price_range, note, image_filename=None):
    activity = Activity(
        user_id=user_id,
        city_id=city_id,
        name=name,
        category=category,
        rating=rating,
        price_range=price_range,
        note=note,
        image_filename=image_filename
    )
    db.session.add(activity)
    db.session.commit()
    return activity

# ── Update ────────────────────────────────────────────────────────

def update_activity(activity_id, user_id, name, category, rating, price_range, note, new_image=None, upload_folder=None):
    activity = Activity.query.filter_by(id=activity_id, user_id=user_id).first_or_404()
    activity.name        = name
    activity.category    = category
    activity.rating      = rating
    activity.price_range = price_range
    activity.note        = note
    if new_image and upload_folder:
        if activity.image_filename:
            old_path = os.path.join(upload_folder, activity.image_filename)
            if os.path.exists(old_path):
                os.remove(old_path)
        activity.image_filename = new_image
    db.session.commit()
    return activity

def update_place(place_id, user_id, name, category, rating, note, new_image=None, upload_folder=None):
    place = Place.query.filter_by(id=place_id, user_id=user_id).first_or_404()
    place.name     = name
    place.category = category
    place.rating   = rating
    place.note     = note
    if new_image and upload_folder:
        if place.image_filename:
            old_path = os.path.join(upload_folder, place.image_filename)
            if os.path.exists(old_path):
                os.remove(old_path)
        place.image_filename = new_image
    db.session.commit()
    return place

# ── Delete ────────────────────────────────────────────────────────

def delete_activity(activity_id, user_id, upload_folder=None):
    activity = Activity.query.filter_by(id=activity_id, user_id=user_id).first_or_404()
    if upload_folder and activity.image_filename:
        img_path = os.path.join(upload_folder, activity.image_filename)
        if os.path.exists(img_path):
            os.remove(img_path)
    db.session.delete(activity)
    db.session.commit()

def delete_place(place_id, user_id, upload_folder=None):
    place = Place.query.filter_by(id=place_id, user_id=user_id).first_or_404()
    if upload_folder and place.image_filename:
        img_path = os.path.join(upload_folder, place.image_filename)
        if os.path.exists(img_path):
            os.remove(img_path)
    db.session.delete(place)
    db.session.commit()

# ── Read ──────────────────────────────────────────────────────────

def get_latest_entries(user_id, limit=5):
    places = Place.query.filter_by(user_id=user_id).order_by(Place.visited_at.desc()).limit(limit).all()
    activities = Activity.query.filter_by(user_id=user_id).order_by(Activity.created_at.desc()).limit(limit).all()

    combined = []
    for p in places:
        combined.append({
            'type':      'place',
            'name':      p.name,
            'city_name': p.city.name,
            'city_slug': p.city.slug,
            'image':     p.image_filename,
            'date':      p.visited_at
        })
    for a in activities:
        combined.append({
            'type':      'activity',
            'name':      a.name,
            'city_name': a.city.name,
            'city_slug': a.city.slug,
            'image':     a.image_filename,
            'date':      a.created_at
        })

    combined.sort(key=lambda x: x['date'] if x['date'] is not None else datetime.min, reverse=True)
    return combined[:limit]
