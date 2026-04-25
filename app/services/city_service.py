from app.models.city import City
from app.database import db

def get_all_cities():
    return City.query.all()

def get_city_by_slug(slug):
    return City.query.filter_by(slug=slug).first()

from flask_login import current_user

def get_cities_as_dict():
    cities = City.query.all()
    user_id = current_user.id if current_user.is_authenticated else None
    return [c.to_dict(user_id=user_id) for c in cities]

# Optional: a method to seed cities if empty
def seed_turkey_cities_if_empty():
    all_81_cities = [
        {"name": "Adana", "slug": "adana", "lat": 37.0, "lng": 35.3, "region": "Akdeniz"},
        {"name": "Adıyaman", "slug": "adiyaman", "lat": 37.7, "lng": 38.2, "region": "Güneydoğu Anadolu"},
        {"name": "Afyonkarahisar", "slug": "afyonkarahisar", "lat": 38.7, "lng": 30.5, "region": "Ege"},
        {"name": "Ağrı", "slug": "agri", "lat": 39.7, "lng": 43.0, "region": "Doğu Anadolu"},
        {"name": "Amasya", "slug": "amasya", "lat": 40.6, "lng": 35.8, "region": "Karadeniz"},
        {"name": "Ankara", "slug": "ankara", "lat": 39.9, "lng": 32.8, "region": "İç Anadolu"},
        {"name": "Antalya", "slug": "antalya", "lat": 36.8, "lng": 30.7, "region": "Akdeniz"},
        {"name": "Artvin", "slug": "artvin", "lat": 41.1, "lng": 41.8, "region": "Karadeniz"},
        {"name": "Aydın", "slug": "aydin", "lat": 37.8, "lng": 27.8, "region": "Ege"},
        {"name": "Balıkesir", "slug": "balikesir", "lat": 39.6, "lng": 27.8, "region": "Marmara"},
        {"name": "Bilecik", "slug": "bilecik", "lat": 40.1, "lng": 29.9, "region": "Marmara"},
        {"name": "Bingöl", "slug": "bingol", "lat": 38.8, "lng": 40.4, "region": "Doğu Anadolu"},
        {"name": "Bitlis", "slug": "bitlis", "lat": 38.4, "lng": 42.1, "region": "Doğu Anadolu"},
        {"name": "Bolu", "slug": "bolu", "lat": 40.7, "lng": 31.6, "region": "Karadeniz"},
        {"name": "Burdur", "slug": "burdur", "lat": 37.7, "lng": 30.2, "region": "Akdeniz"},
        {"name": "Bursa", "slug": "bursa", "lat": 40.1, "lng": 29.0, "region": "Marmara"},
        {"name": "Çanakkale", "slug": "canakkale", "lat": 40.1, "lng": 26.4, "region": "Marmara"},
        {"name": "Çankırı", "slug": "cankiri", "lat": 40.6, "lng": 33.6, "region": "İç Anadolu"},
        {"name": "Çorum", "slug": "corum", "lat": 40.5, "lng": 34.9, "region": "Karadeniz"},
        {"name": "Denizli", "slug": "denizli", "lat": 37.7, "lng": 29.0, "region": "Ege"},
        {"name": "Diyarbakır", "slug": "diyarbakir", "lat": 37.9, "lng": 40.2, "region": "Güneydoğu Anadolu"},
        {"name": "Edirne", "slug": "edirne", "lat": 41.6, "lng": 26.5, "region": "Marmara"},
        {"name": "Elazığ", "slug": "elazig", "lat": 38.6, "lng": 39.2, "region": "Doğu Anadolu"},
        {"name": "Erzincan", "slug": "erzincan", "lat": 39.7, "lng": 39.4, "region": "Doğu Anadolu"},
        {"name": "Erzurum", "slug": "erzurum", "lat": 39.9, "lng": 41.2, "region": "Doğu Anadolu"},
        {"name": "Eskişehir", "slug": "eskisehir", "lat": 39.7, "lng": 30.5, "region": "İç Anadolu"},
        {"name": "Gaziantep", "slug": "gaziantep", "lat": 37.0, "lng": 37.3, "region": "Güneydoğu Anadolu"},
        {"name": "Giresun", "slug": "giresun", "lat": 40.9, "lng": 38.3, "region": "Karadeniz"},
        {"name": "Gümüşhane", "slug": "gumushane", "lat": 40.4, "lng": 39.4, "region": "Karadeniz"},
        {"name": "Hakkâri", "slug": "hakkari", "lat": 37.5, "lng": 43.7, "region": "Doğu Anadolu"},
        {"name": "Hatay", "slug": "hatay", "lat": 36.2, "lng": 36.1, "region": "Akdeniz"},
        {"name": "Isparta", "slug": "isparta", "lat": 37.7, "lng": 30.5, "region": "Akdeniz"},
        {"name": "Mersin", "slug": "mersin", "lat": 36.8, "lng": 34.6, "region": "Akdeniz"},
        {"name": "İstanbul", "slug": "istanbul", "lat": 41.0, "lng": 28.9, "region": "Marmara"},
        {"name": "İzmir", "slug": "izmir", "lat": 38.4, "lng": 27.1, "region": "Ege"},
        {"name": "Kars", "slug": "kars", "lat": 40.6, "lng": 43.1, "region": "Doğu Anadolu"},
        {"name": "Kastamonu", "slug": "kastamonu", "lat": 41.3, "lng": 33.7, "region": "Karadeniz"},
        {"name": "Kayseri", "slug": "kayseri", "lat": 38.7, "lng": 35.4, "region": "İç Anadolu"},
        {"name": "Kırklareli", "slug": "kirklareli", "lat": 41.7, "lng": 27.2, "region": "Marmara"},
        {"name": "Kırşehir", "slug": "kirsehir", "lat": 39.1, "lng": 34.1, "region": "İç Anadolu"},
        {"name": "Kocaeli", "slug": "kocaeli", "lat": 40.7, "lng": 29.9, "region": "Marmara"},
        {"name": "Konya", "slug": "konya", "lat": 37.8, "lng": 32.4, "region": "İç Anadolu"},
        {"name": "Kütahya", "slug": "kutahya", "lat": 39.4, "lng": 29.9, "region": "Ege"},
        {"name": "Malatya", "slug": "malatya", "lat": 38.3, "lng": 38.3, "region": "Doğu Anadolu"},
        {"name": "Manisa", "slug": "manisa", "lat": 38.6, "lng": 27.4, "region": "Ege"},
        {"name": "Kahramanmaraş", "slug": "kahramanmaras", "lat": 37.5, "lng": 36.9, "region": "Akdeniz"},
        {"name": "Mardin", "slug": "mardin", "lat": 37.3, "lng": 40.7, "region": "Güneydoğu Anadolu"},
        {"name": "Muğla", "slug": "mugla", "lat": 37.2, "lng": 28.3, "region": "Ege"},
        {"name": "Muş", "slug": "mus", "lat": 38.7, "lng": 41.5, "region": "Doğu Anadolu"},
        {"name": "Nevşehir", "slug": "nevsehir", "lat": 38.6, "lng": 34.7, "region": "İç Anadolu"},
        {"name": "Niğde", "slug": "nigde", "lat": 37.9, "lng": 34.6, "region": "İç Anadolu"},
        {"name": "Ordu", "slug": "ordu", "lat": 40.9, "lng": 37.8, "region": "Karadeniz"},
        {"name": "Rize", "slug": "rize", "lat": 41.0, "lng": 40.5, "region": "Karadeniz"},
        {"name": "Sakarya", "slug": "sakarya", "lat": 40.7, "lng": 30.3, "region": "Marmara"},
        {"name": "Samsun", "slug": "samsun", "lat": 41.2, "lng": 36.3, "region": "Karadeniz"},
        {"name": "Siirt", "slug": "siirt", "lat": 37.9, "lng": 41.9, "region": "Güneydoğu Anadolu"},
        {"name": "Sinop", "slug": "sinop", "lat": 42.0, "lng": 35.1, "region": "Karadeniz"},
        {"name": "Sivas", "slug": "sivas", "lat": 39.7, "lng": 37.0, "region": "İç Anadolu"},
        {"name": "Tekirdağ", "slug": "tekirdag", "lat": 40.9, "lng": 27.5, "region": "Marmara"},
        {"name": "Tokat", "slug": "tokat", "lat": 40.3, "lng": 36.5, "region": "Karadeniz"},
        {"name": "Trabzon", "slug": "trabzon", "lat": 41.0, "lng": 39.7, "region": "Karadeniz"},
        {"name": "Tunceli", "slug": "tunceli", "lat": 39.1, "lng": 39.5, "region": "Doğu Anadolu"},
        {"name": "Şanlıurfa", "slug": "sanliurfa", "lat": 37.1, "lng": 38.7, "region": "Güneydoğu Anadolu"},
        {"name": "Uşak", "slug": "usak", "lat": 38.6, "lng": 29.4, "region": "Ege"},
        {"name": "Van", "slug": "van", "lat": 38.5, "lng": 43.3, "region": "Doğu Anadolu"},
        {"name": "Yozgat", "slug": "yozgat", "lat": 39.8, "lng": 34.8, "region": "İç Anadolu"},
        {"name": "Zonguldak", "slug": "zonguldak", "lat": 41.4, "lng": 31.7, "region": "Karadeniz"},
        {"name": "Aksaray", "slug": "aksaray", "lat": 38.3, "lng": 34.0, "region": "İç Anadolu"},
        {"name": "Bayburt", "slug": "bayburt", "lat": 40.2, "lng": 40.2, "region": "Karadeniz"},
        {"name": "Karaman", "slug": "karaman", "lat": 37.1, "lng": 33.2, "region": "İç Anadolu"},
        {"name": "Kırıkkale", "slug": "kirikkale", "lat": 39.8, "lng": 33.5, "region": "İç Anadolu"},
        {"name": "Batman", "slug": "batman", "lat": 37.8, "lng": 41.1, "region": "Güneydoğu Anadolu"},
        {"name": "Şırnak", "slug": "sirnak", "lat": 37.5, "lng": 42.4, "region": "Güneydoğu Anadolu"},
        {"name": "Bartın", "slug": "bartin", "lat": 41.6, "lng": 32.3, "region": "Karadeniz"},
        {"name": "Ardahan", "slug": "ardahan", "lat": 41.1, "lng": 42.7, "region": "Doğu Anadolu"},
        {"name": "Iğdır", "slug": "igdir", "lat": 39.9, "lng": 44.0, "region": "Doğu Anadolu"},
        {"name": "Yalova", "slug": "yalova", "lat": 40.6, "lng": 29.2, "region": "Marmara"},
        {"name": "Karabük", "slug": "karabuk", "lat": 41.2, "lng": 32.6, "region": "Karadeniz"},
        {"name": "Kilis", "slug": "kilis", "lat": 36.7, "lng": 37.1, "region": "Güneydoğu Anadolu"},
        {"name": "Osmaniye", "slug": "osmaniye", "lat": 37.2, "lng": 36.2, "region": "Akdeniz"},
        {"name": "Düzce", "slug": "duzce", "lat": 40.8, "lng": 31.1, "region": "Karadeniz"}
    ]
    
    current_count = City.query.count()
    if current_count < 81:
        # Get existing slugs to avoid duplicates
        existing_slugs = {c.slug for c in City.query.all()}
        for c_data in all_81_cities:
            if c_data['slug'] not in existing_slugs:
                city = City(
                    name=c_data['name'], 
                    slug=c_data['slug'], 
                    latitude=c_data['lat'], 
                    longitude=c_data['lng'],
                    region=c_data['region']
                )
                db.session.add(city)
        db.session.commit()
        print(f"Cities seeded! Total: {City.query.count()}")
