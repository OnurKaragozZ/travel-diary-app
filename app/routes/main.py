from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.database import db
from app.services.entry_service import get_latest_entries
from app.models.activity import Activity
from app.models.place import Place
from app.models.city import City
from app.models.capsule import TimeCapsule

bp = Blueprint('main', __name__)

@bp.route('/')
@login_required
def index():
    from app.services.city_service import seed_turkey_cities_if_empty
    seed_turkey_cities_if_empty()
    latest_entries = get_latest_entries(user_id=current_user.id, limit=5)
    return render_template('map.html', latest_entries=latest_entries)

@bp.route('/memories')
@login_required
def memories():
    user_activities = Activity.query.filter(Activity.user_id == current_user.id, Activity.image_filename != None).all()
    user_places = Place.query.filter(Place.user_id == current_user.id, Place.image_filename != None).all()
    
    all_memories = []
    for item in user_activities:
        all_memories.append({
            'id': item.id, 'name': item.name, 'image': item.image_filename,
            'city': item.city.name if item.city else "Bilinmiyor",
            'type': 'activity', 'category': item.category or 'Genel',
            'rating': item.rating, 'date': item.created_at
        })
    for item in user_places:
        all_memories.append({
            'id': item.id, 'name': item.name, 'image': item.image_filename,
            'city': item.city.name if item.city else "Bilinmiyor",
            'type': 'place', 'category': item.category or 'Lokasyon',
            'rating': item.rating, 'date': item.created_at
        })
    all_memories.sort(key=lambda x: x['date'], reverse=True)
    return render_template('memories.html', memories=all_memories)

@bp.route('/dashboard')
@login_required
def dashboard():
    # 1. Temel Sayılar
    all_activities = Activity.query.filter_by(user_id=current_user.id).all()
    all_places = Place.query.filter_by(user_id=current_user.id).all()
    
    # Gezilen şehirleri bul (unique city ids)
    visited_city_ids = set([a.city_id for a in all_activities] + [p.city_id for p in all_places])
    visited_cities = [db.session.get(City, cid) for cid in visited_city_ids]
    
    total_visited = len(visited_city_ids)
    progress_percent = round((total_visited / 81) * 100, 1) if total_visited > 0 else 0
    
    # 2. Kategori Dağılımı
    categories = {}
    for item in (all_activities + all_places):
        cat = item.category or "Diğer"
        categories[cat] = categories.get(cat, 0) + 1
    
    region_stats = {}
    for city in visited_cities:
        if not city: continue
        r = city.region or "Diğer"
        region_stats[r] = region_stats.get(r, 0) + 1
                
    # 4. En yüksek puanlılar
    top_entries = sorted(all_activities + all_places, key=lambda x: (x.rating or 0), reverse=True)[:5]

    # 5. Zaman Kapsülü İstatistikleri
    all_capsules = TimeCapsule.query.filter_by(user_id=current_user.id).all()
    capsules_ready = len([c for c in all_capsules if c.is_unlocked])

    stats = {
        'total_visited': total_visited,
        'total_entries': len(all_activities) + len(all_places),
        'progress_percent': progress_percent,
        'categories': categories,
        'region_stats': region_stats,
        'top_entries': top_entries,
        'total_capsules': len(all_capsules),
        'capsules_ready': capsules_ready
    }
    
    return render_template('dashboard.html', stats=stats)

@bp.route('/timeline')
@login_required
def timeline():
    from collections import defaultdict
    
    all_activities = Activity.query.filter_by(user_id=current_user.id).all()
    all_places = Place.query.filter_by(user_id=current_user.id).all()
    
    # Tüm kayıtları ortak bir şemada birleştirelim
    entries = []
    for a in all_activities:
        entries.append({
            'type': 'activity',
            'name': a.name,
            'city': a.city.name if a.city else 'Bilinmiyor',
            'date': a.created_at,
            'category': a.category,
            'rating': a.rating,
            'image': a.image_filename
        })
    for p in all_places:
        entries.append({
            'type': 'place',
            'name': p.name,
            'city': p.city.name if p.city else 'Bilinmiyor',
            'date': p.created_at,
            'category': p.category,
            'rating': p.rating,
            'image': p.image_filename
        })
        
    # Tarihe göre sırala (Yeni -> Eski)
    entries.sort(key=lambda x: x['date'], reverse=True)
    
    # Aylara göre grupla
    grouped_entries = defaultdict(list)
    for entry in entries:
        # "Ocak 2024" formatında anahtar
        month_year = entry['date'].strftime("%B %Y")
        # Türkçe ay isimleri için ufak bir rehber (isteğe bağlı ama şık olur)
        month_year = month_year.replace("January", "Ocak").replace("February", "Şubat") \
                               .replace("March", "Mart").replace("April", "Nisan") \
                               .replace("May", "Mayıs").replace("June", "Haziran") \
                               .replace("July", "Temmuz").replace("August", "Ağustos") \
                               .replace("September", "Eylül").replace("October", "Ekim") \
                               .replace("November", "Kasım").replace("December", "Aralık")
        grouped_entries[month_year].append(entry)
        
    return render_template('timeline.html', timeline_data=grouped_entries)
