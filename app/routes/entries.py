from flask import Blueprint, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
import uuid

from app.services.entry_service import (
    add_place, add_activity,
    update_place, update_activity,
    delete_place, delete_activity,
)
from app.models.activity import Activity
from app.models.place import Place

bp = Blueprint('entries', __name__)


# ── Helpers ───────────────────────────────────────────────────────

def save_uploaded_image(file):
    """Validate & save uploaded image; return filename or None."""
    if file and file.filename != '':
        ext = file.filename.rsplit('.', 1)[1].lower() if '.' in file.filename else ''
        if ext in ['png', 'jpg', 'jpeg', 'gif', 'webp']:
            filename = secure_filename(f"{uuid.uuid4().hex}.{ext}")
            save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(save_path)
            return filename
    return None


def _upload_folder():
    return current_app.config['UPLOAD_FOLDER']


# ═══════════════════════════════════════
#  PLACE  — Create / Edit / Delete
# ═══════════════════════════════════════

@bp.route('/place', methods=['POST'])
@login_required
def add_new_place():
    city_id  = request.form.get('city_id')
    slug     = request.form.get('city_slug')
    name     = request.form.get('name')
    category = request.form.get('category')
    rating   = request.form.get('rating', type=int)
    note     = request.form.get('note')

    file           = request.files.get('image')
    image_filename = save_uploaded_image(file)

    if city_id and name:
        add_place(current_user.id, city_id, name, category, rating, note, image_filename)
        flash('Yer başarıyla eklendi!', 'success')

    return redirect(url_for('cities.city_detail', slug=slug))


@bp.route('/place/<int:place_id>/edit', methods=['POST'])
@login_required
def edit_place(place_id):
    place = Place.query.filter_by(id=place_id, user_id=current_user.id).first_or_404()
    slug  = place.city.slug

    name     = request.form.get('name', place.name)
    category = request.form.get('category', place.category)
    rating   = request.form.get('rating', type=int) or place.rating
    note     = request.form.get('note', place.note)

    file      = request.files.get('image')
    new_image = save_uploaded_image(file)

    update_place(place_id, current_user.id, name, category, rating, note,
                 new_image=new_image, upload_folder=_upload_folder())
    flash('Yer güncellendi.', 'success')
    return redirect(url_for('cities.city_detail', slug=slug) + '#places-pane')


@bp.route('/place/<int:place_id>/delete', methods=['POST'])
@login_required
def delete_place_view(place_id):
    place = Place.query.filter_by(id=place_id, user_id=current_user.id).first_or_404()
    slug  = place.city.slug
    delete_place(place_id, current_user.id, upload_folder=_upload_folder())
    flash('Yer silindi.', 'info')
    return redirect(url_for('cities.city_detail', slug=slug) + '#places-pane')


# ═══════════════════════════════════════
#  ACTIVITY  — Create / Edit / Delete
# ═══════════════════════════════════════

@bp.route('/activity', methods=['POST'])
@login_required
def add_new_activity():
    city_id     = request.form.get('city_id')
    slug        = request.form.get('city_slug')
    name        = request.form.get('name')
    category    = request.form.get('category')
    rating      = request.form.get('rating', type=int)
    price_range = request.form.get('price_range')
    note        = request.form.get('note')

    file           = request.files.get('image')
    image_filename = save_uploaded_image(file)

    if city_id and name:
        add_activity(current_user.id, city_id, name, category, rating, price_range, note, image_filename)
        flash('Aktivite başarıyla eklendi!', 'success')

    return redirect(url_for('cities.city_detail', slug=slug))


@bp.route('/activity/<int:activity_id>/edit', methods=['POST'])
@login_required
def edit_activity(activity_id):
    activity = Activity.query.filter_by(id=activity_id, user_id=current_user.id).first_or_404()
    slug     = activity.city.slug

    name        = request.form.get('name', activity.name)
    category    = request.form.get('category', activity.category)
    rating      = request.form.get('rating', type=int) or activity.rating
    price_range = request.form.get('price_range', activity.price_range)
    note        = request.form.get('note', activity.note)

    file      = request.files.get('image')
    new_image = save_uploaded_image(file)

    update_activity(activity_id, current_user.id, name, category, rating, price_range, note,
                    new_image=new_image, upload_folder=_upload_folder())
    flash('Aktivite güncellendi.', 'success')
    return redirect(url_for('cities.city_detail', slug=slug) + '#activities-pane')


@bp.route('/activity/<int:activity_id>/delete', methods=['POST'])
@login_required
def delete_activity_view(activity_id):
    activity = Activity.query.filter_by(id=activity_id, user_id=current_user.id).first_or_404()
    slug     = activity.city.slug
    delete_activity(activity_id, current_user.id, upload_folder=_upload_folder())
    flash('Aktivite silindi.', 'info')
    return redirect(url_for('cities.city_detail', slug=slug) + '#activities-pane')
