from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, time

db = SQLAlchemy()

class Station(db.Model):
    __tablename__ = "station"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class Train(db.Model):
    __tablename__ = "train"

    id = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.String(20))
    route = db.Column(db.String(200))
    departure_time = db.Column(db.Time)
    platform = db.Column(db.String(10))

    station_id = db.Column(
        db.Integer,
        db.ForeignKey("station.id")
    )

    def status(self):
        now = datetime.now().time()

        if now < self.departure_time:
            return "Ожидается"
        elif (datetime.combine(datetime.today(), now)
              - datetime.combine(datetime.today(), self.departure_time)).seconds < 900:
            return "Посадка"
        else:
            return "Уехал"
