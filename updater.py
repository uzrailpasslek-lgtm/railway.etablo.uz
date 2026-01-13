from models import db, Train
from datetime import datetime
import random

def update_schedule(app, socketio, station_id):
    fake_trains = [
        ("001A", "Tashkent → Samarkand"),
        ("045B", "Tashkent → Bukhara"),
        ("777C", "Tashkent → Khiva"),
    ]

    with app.app_context():
        Train.query.filter_by(station_id=station_id).delete()

        for num, route in fake_trains:
            train = Train(
                number=num,
                route=route,
                departure_time=datetime.now().strftime("%H:%M"),
                platform=str(random.randint(1, 6)),
                station_id=station_id
            )
            db.session.add(train)

        db.session.commit()

    socketio.emit("update")
