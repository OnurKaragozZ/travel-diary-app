from app import create_app
from app.database import db

app = create_app()

@app.cli.command("seed")
def seed():
    """Seed the database with sample Turkey cities."""
    from app.services.city_service import seed_turkey_cities_if_empty
    with app.app_context():
        db.create_all()
        seed_turkey_cities_if_empty()

if __name__ == '__main__':
    with app.app_context():
        from app.services.city_service import seed_turkey_cities_if_empty
        seed_turkey_cities_if_empty()
    app.run(debug=True)
