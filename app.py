from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, time

app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
# ---------- MODELS ----------
class Station(db.Model):
    __tablename__ = 'station'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

class Train(db.Model):
    __tablename__ = 'train'
    id = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.String(20), nullable=False)
    route = db.Column(db.String(200), nullable=False)
    departure_time = db.Column(db.Time, nullable=False)
    platform = db.Column(db.String(10), nullable=False)
    station_id = db.Column(db.Integer, db.ForeignKey('station.id'), nullable=False)

    def minutes_left(self):
        now = datetime.now()
        dep = datetime.combine(datetime.today(), self.departure_time)
        return int((dep - now).total_seconds() / 60)
    def status(self):
        now = datetime.now()

        dep_datetime = datetime.combine(
            datetime.today(),
            self.departure_time
        )

        diff_minutes = (dep_datetime - now).total_seconds() / 60

        if diff_minutes > 15:
            return "Ожидается"

        if 0 <= diff_minutes <= 15:
            return "Посадка"

        return "Уехал"

    def status_class(self):
        now = datetime.now()

        dep_datetime = datetime.combine(
            datetime.today(),
            self.departure_time
        )

        diff_minutes = (dep_datetime - now).total_seconds() / 60

        if diff_minutes > 15:
            return "wait"

        if 0 <= diff_minutes <= 15:
            return "boarding"

        return "left"


    class Admin(db.Model):
        __tablename__ = 'admin'

        id = db.Column(db.Integer, primary_key=True)
        login = db.Column(db.String(50), unique=True, nullable=False)
        password = db.Column(db.String(100), nullable=False)

        station_id = db.Column(
            db.Integer,
            db.ForeignKey('station.id'),
            nullable=False
        )

    def status(self):
        now = datetime.now()

        dep_datetime = datetime.combine(
            datetime.today(),
            self.departure_time
        )

        diff_minutes = (dep_datetime - now).total_seconds() / 60

        if diff_minutes > 30:
            return "Ожидается"

        if 0 <= diff_minutes <= 30:
            return "Посадка"

        return "Уехал"

with app.app_context():
    db.create_all()

    if Station.query.count() == 0:
        db.session.add_all([
            Station(name="Tashkent"),
            Station(name="Samarkand"),
            Station(name="Bukhara")
        ])
        db.session.commit()

# ---------- ADMIN ----------
@app.route('/')
def admin():
    return render_template(
        'admin.html',
        stations=Station.query.all(),
        trains=Train.query.order_by(Train.departure_time).all()
    )

@app.route('/admin/add_train', methods=['POST'])
def add_train():
    from datetime import datetime

    departure = datetime.strptime(
        request.form['departure_time'][:5], "%H:%M"
    ).time()

    train = Train(
        number=request.form['number'],
        route=request.form['route'],
        departure_time=departure,
        platform=request.form['platform'],
        station_id=int(request.form['station_id'])
    )

    db.session.add(train)
    db.session.commit()
    return redirect('/')

@app.route('/admin/delete/<int:id>')
def delete_train(id):
    Train.query.filter_by(id=id).delete()
    db.session.commit()
    return redirect('/')

@app.route('/admin/edit/<int:id>', methods=['GET', 'POST'])
def edit_train(id):
    train = Train.query.get_or_404(id)

    if request.method == 'POST':
        departure = datetime.strptime(
            request.form['departure_time'][:5], "%H:%M"
        ).time()

        train.number = request.form['number']
        train.route = request.form['route']
        train.departure_time = departure
        train.platform = request.form['platform']
        train.station_id = int(request.form['station_id'])

        db.session.commit()
        return redirect('/')

    return render_template(
        'edit.html',
        train=train,
        stations=Station.query.all()
    )
@app.route('/screen/<int:station_id>')
def screen(station_id):
    station = Station.query.get_or_404(station_id)
    trains = Train.query.filter_by(
        station_id=station_id
    ).order_by(Train.departure_time).all()

    return render_template(
        'screen.html',
        station=station,
        trains=trains
    )
if __name__ == '__main__':
    app.run(debug=True)



