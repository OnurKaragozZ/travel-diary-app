import re

def slugify(text):
    """
    Turkish chars handling and basic slugify.
    """
    if not text:
        return ""
    
    char_map = {
        'ı': 'i', 'ğ': 'g', 'ü': 'u', 'ş': 's', 'ö': 'o', 'ç': 'c',
        'İ': 'i', 'Ğ': 'g', 'Ü': 'u', 'Ş': 's', 'Ö': 'o', 'Ç': 'c'
    }
    
    for tr, en in char_map.items():
        text = text.replace(tr, en)
        
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s-]+', '-', text).strip('-')
    return text

def format_rating(rating):
    """
    Converts 1-5 rating into star strings.
    """
    if not rating:
        return "Bahsedilmedi"
    return "★" * rating + "☆" * (5 - rating)
