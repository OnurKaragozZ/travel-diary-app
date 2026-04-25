import urllib.parse
import urllib.request
import json

from flask import Blueprint, jsonify
from flask_login import login_required
from app.services.city_service import get_cities_as_dict

bp = Blueprint('api', __name__)

@bp.route('/cities.json', methods=['GET'])
def cities_json():
    cities = get_cities_as_dict()
    return jsonify(cities)

@bp.route('/weather/<city_name>', methods=['GET'])
@login_required
def weather(city_name):
    """Fetch live weather from wttr.in — no API key needed."""
    try:
        url = f"https://wttr.in/{urllib.parse.quote(city_name)},Turkey?format=j1"
        req = urllib.request.Request(url, headers={'User-Agent': 'GeziDefteri/1.0'})
        with urllib.request.urlopen(req, timeout=5) as resp:
            raw = json.loads(resp.read().decode())

        current = raw['current_condition'][0]
        code = int(current.get('weatherCode', 113))

        # Code-based Turkish descriptions — covers ALL wttr.in weather codes
        code_to_tr = {
            113: ('Güneşli', 'sunny'),
            116: ('Parçalı Bulutlu', 'partly_cloudy'),
            119: ('Bulutlu', 'cloudy'),
            122: ('Kapalı', 'cloudy'),
            143: ('Hafif Sisli', 'fog'),
            176: ('Lokal Yağmur', 'rain'),
            179: ('Lokal Kar', 'snow'),
            182: ('Lokal Karla Karışık Yağmur', 'rain'),
            185: ('Lokal Dondurucu Çiseleme', 'rain'),
            200: ('Yakın Civarda Gök Gürültüsü', 'storm'),
            227: ('Tipi', 'snow'),
            230: ('Kar Fırtınası', 'snow'),
            248: ('Sisli', 'fog'),
            260: ('Dondurucu Sis', 'fog'),
            263: ('Lokal Hafif Çiseleme', 'rain'),
            266: ('Hafif Çiseleme', 'rain'),
            281: ('Dondurucu Çiseleme', 'rain'),
            284: ('Yoğun Dondurucu Çiseleme', 'rain'),
            293: ('Lokal Hafif Yağmur', 'rain'),
            296: ('Hafif Yağmur', 'rain'),
            299: ('Lokal Orta Şiddetli Yağmur', 'rain'),
            302: ('Orta Şiddetli Yağmur', 'rain'),
            305: ('Lokal Yoğun Yağmur', 'rain'),
            308: ('Yoğun Yağmur', 'rain'),
            311: ('Hafif Karla Karışık Yağmur', 'rain'),
            314: ('Orta/Yoğun Karla Karışık Yağmur', 'rain'),
            317: ('Hafif Karla Karışık Sağanak', 'rain'),
            320: ('Yoğun Karla Karışık Sağanak', 'rain'),
            323: ('Lokal Hafif Kar', 'snow'),
            326: ('Hafif Kar', 'snow'),
            329: ('Lokal Orta Şiddetli Kar', 'snow'),
            332: ('Orta Şiddetli Kar', 'snow'),
            335: ('Lokal Yoğun Kar', 'snow'),
            338: ('Yoğun Kar', 'snow'),
            350: ('Dolu', 'snow'),
            353: ('Hafif Sağanak Yağış', 'rain'),
            356: ('Orta/Yoğun Sağanak', 'rain'),
            359: ('Sel Gibi Yağış', 'rain'),
            362: ('Hafif Karla Karışık Sağanak', 'rain'),
            365: ('Yoğun Karla Karışık Sağanak', 'rain'),
            368: ('Hafif Kar Sağanağı', 'snow'),
            371: ('Yoğun Kar Sağanağı', 'snow'),
            374: ('Hafif Dolu Sağanağı', 'snow'),
            377: ('Yoğun Dolu Sağanağı', 'snow'),
            386: ('Gök Gürültülü Lokal Yağmur', 'storm'),
            389: ('Gök Gürültülü Yoğun Yağmur', 'storm'),
            392: ('Gök Gürültülü Lokal Kar', 'storm'),
            395: ('Gök Gürültülü Yoğun Kar', 'storm'),
        }
        desc, category = code_to_tr.get(code, ('Hava Bilinmiyor', 'cloudy'))

        return jsonify({
            'ok': True,
            'city': city_name,
            'temp_c': current.get('temp_C', '?'),
            'feels_like': current.get('FeelsLikeC', '?'),
            'humidity': current.get('humidity', '?'),
            'wind_kmph': current.get('windspeedKmph', '?'),
            'desc': desc,
            'category': category,
            'icon': _weather_emoji(code)
        })
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)})


def _weather_emoji(code):
    if code == 113:   return '☀️'
    elif code <= 116: return '⛅'
    elif code <= 122: return '☁️'
    elif code <= 200: return '🌫️'
    elif code <= 263: return '🌦️'
    elif code <= 350: return '🌧️'
    elif code <= 368: return '🌨️'
    elif code <= 395: return '⛈️'
    else:             return '🌡️'
