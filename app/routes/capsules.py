"""
capsules.py — Zaman Kapsülü Blueprint
  GET  /capsules            → liste + oluşturma formu
  POST /capsules/create     → yeni kapsül oluştur
  GET  /capsules/<id>/open  → kilidi açılmış kapsülü görüntüle (AJAX-friendly)
  POST /capsules/<id>/delete → kapsülü sil
"""

from flask import (
    Blueprint, render_template, redirect, url_for,
    flash, request, jsonify, abort, current_app
)
from flask_login import login_required, current_user
from datetime import datetime, timezone, timedelta

# Türkiye saati: UTC+3
TZ_OFFSET = timedelta(hours=3)
import os, uuid
from werkzeug.utils import secure_filename

from app.database import db
from app.models.capsule import TimeCapsule
from app.models.city import City

bp = Blueprint('capsules', __name__)


# ── Helpers ──────────────────────────────────────────────────────────

def _save_image(file):
    """Görsel yükle; dosya adını döndür veya None."""
    if file and file.filename:
        ext = file.filename.rsplit('.', 1)[-1].lower()
        if ext in {'png', 'jpg', 'jpeg', 'gif', 'webp'}:
            fname = secure_filename(f"{uuid.uuid4().hex}.{ext}")
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], fname))
            return fname
    return None


# ── Routes ───────────────────────────────────────────────────────────

@bp.route('/')
@login_required
def capsule_list():
    """Ana kapsül sayfası — tüm kapsülleri göster."""
    capsules = (
        TimeCapsule.query
        .filter_by(user_id=current_user.id)
        .order_by(TimeCapsule.unlock_at.asc())
        .all()
    )
    cities = City.query.order_by(City.name).all()

    locked   = [c for c in capsules if not c.is_unlocked]
    unlocked = [c for c in capsules if c.is_unlocked]

    return render_template(
        'capsules.html',
        locked=locked,
        unlocked=unlocked,
        cities=cities,
        total=len(capsules),
    )


@bp.route('/create', methods=['POST'])
@login_required
def create_capsule():
    """Yeni zaman kapsülü oluştur."""
    title      = request.form.get('title', '').strip()
    message    = request.form.get('message', '').strip()
    unlock_str = request.form.get('unlock_at', '').strip()
    city_id    = request.form.get('city_id') or None
    mood       = request.form.get('mood') or None

    # Temel doğrulama
    if not title or not message or not unlock_str:
        flash('Lütfen başlık, mesaj ve kilit açılma tarihini doldurun.', 'warning')
        return redirect(url_for('capsules.capsule_list'))

    try:
        # Formdan gelen saat yerel saat (UTC+3); UTC'ye çevirerek saklıyoruz
        unlock_local = datetime.strptime(unlock_str, '%Y-%m-%dT%H:%M')
        unlock_at = unlock_local - TZ_OFFSET  # UTC'ye çevir
    except ValueError:
        flash('Geçersiz tarih formatı.', 'danger')
        return redirect(url_for('capsules.capsule_list'))

    if unlock_at <= datetime.utcnow():
        flash('Kilit açılma tarihi gelecekte olmalıdır.', 'warning')
        return redirect(url_for('capsules.capsule_list'))

    image_filename = _save_image(request.files.get('image'))

    capsule = TimeCapsule(
        user_id        = current_user.id,
        city_id        = city_id,
        title          = title,
        message        = message,
        mood           = mood,
        unlock_at      = unlock_at,
        image_filename = image_filename,
    )
    db.session.add(capsule)
    db.session.commit()

    flash(f'🔮 Kapsülün mühürlendi! {capsule.days_remaining} gün sonra açılacak.', 'success')
    return redirect(url_for('capsules.capsule_list'))


@bp.route('/<int:capsule_id>/open')
@login_required
def open_capsule(capsule_id):
    """
    Kilidi açık bir kapsülü görüntüle.
    Hem tam sayfa render hem de AJAX JSON desteği sunar.
    """
    capsule = TimeCapsule.query.filter_by(
        id=capsule_id, user_id=current_user.id
    ).first_or_404()

    if not capsule.is_unlocked:
        if request.accept_mimetypes.accept_json:
            return jsonify({'error': 'Kapsül henüz açılmadı.', 'days_remaining': capsule.days_remaining}), 403
        flash('Bu kapsülün kilidi henüz açılmadı. 🔒', 'warning')
        return redirect(url_for('capsules.capsule_list'))

    # İlk açılışı kaydet
    if capsule.opened_at is None:
        capsule.opened_at = datetime.utcnow()
        db.session.commit()

    return render_template('capsule_open.html', capsule=capsule)


@bp.route('/<int:capsule_id>/open-ajax')
@login_required
def open_capsule_ajax(capsule_id):
    """Sadece JSON döndüren AJAX endpoint."""
    capsule = TimeCapsule.query.filter_by(
        id=capsule_id, user_id=current_user.id
    ).first_or_404()

    if not capsule.is_unlocked:
        return jsonify({'ok': False, 'error': 'Henüz açılamaz', 'days_remaining': capsule.days_remaining}), 403

    if capsule.opened_at is None:
        capsule.opened_at = datetime.utcnow()
        db.session.commit()

    return jsonify({
        'ok':       True,
        'id':       capsule.id,
        'title':    capsule.title,
        'message':  capsule.message,
        'mood':     capsule.mood,
        'city':     capsule.city.name if capsule.city else None,
        'city_slug': capsule.city.slug if capsule.city else None,
        'created_at':  (capsule.created_at + TZ_OFFSET).strftime('%d.%m.%Y %H:%M'),
        'unlock_at':   (capsule.unlock_at  + TZ_OFFSET).strftime('%d.%m.%Y %H:%M'),
        'image_url':   f"/static/uploads/{capsule.image_filename}" if capsule.image_filename else None,
    })


@bp.route('/<int:capsule_id>/delete', methods=['POST'])
@login_required
def delete_capsule(capsule_id):
    """Kapsülü sil (kilit açık olsa bile)."""
    capsule = TimeCapsule.query.filter_by(
        id=capsule_id, user_id=current_user.id
    ).first_or_404()

    # Görseli de sil
    if capsule.image_filename:
        img_path = os.path.join(current_app.config['UPLOAD_FOLDER'], capsule.image_filename)
        if os.path.exists(img_path):
            os.remove(img_path)

    db.session.delete(capsule)
    db.session.commit()
    flash('Kapsül silindi.', 'info')
    return redirect(url_for('capsules.capsule_list'))
