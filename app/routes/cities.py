from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.services.city_service import get_city_by_slug
from app.models.city import City
from app.models.plan import Plan
from app.database import db

bp = Blueprint('cities', __name__)

@bp.route('/<slug>', methods=['GET'])
@login_required
def city_detail(slug):
    city = get_city_by_slug(slug)
    if not city:
        name = request.args.get('name', slug.capitalize())
        city = City(name=name, slug=slug, latitude=0, longitude=0)
        db.session.add(city)
        db.session.commit()
        
    return render_template('city_detail.html', city=city)

@bp.route('/<slug>/plans', methods=['POST'])
@login_required
def add_plan(slug):
    content = request.form.get('content')
    if content:
        new_plan = Plan(user_id=current_user.id, city_slug=slug, content=content)
        db.session.add(new_plan)
        db.session.commit()
        flash('Yol haritasına eklendi!', 'success')
    return redirect(url_for('cities.city_detail', slug=slug))

@bp.route('/plans/<int:plan_id>/delete', methods=['POST'])
@login_required
def delete_plan(plan_id):
    plan = Plan.query.get_or_404(plan_id)
    slug = plan.city_slug
    db.session.delete(plan)
    db.session.commit()
    flash('Plan kaldırıldı.', 'info')
    return redirect(url_for('cities.city_detail', slug=slug))

@bp.route('/plans/<int:plan_id>/toggle', methods=['POST'])
@login_required
def toggle_plan(plan_id):
    plan = Plan.query.get_or_404(plan_id)
    plan.is_completed = not plan.is_completed
    db.session.commit()
    return redirect(url_for('cities.city_detail', slug=plan.city_slug))
