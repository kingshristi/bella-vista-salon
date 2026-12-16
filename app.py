
import os

from flask import (
    Flask,
    render_template,
    abort,
    request,
    redirect,
    url_for
)

import db

app = Flask(__name__, instance_relative_config=True)

app.config["DATABASE"] = os.path.join(
    app.instance_path,
    "salon.sqlite"
)

os.makedirs(app.instance_path, exist_ok=True)

db.init_app(app)


# Sample salon services

# Sample salon services
SAMPLE_SERVICES = [
    {
        "id": 1,
        "name": "Women's Haircut",
        "category": "Haircuts",
        "price_cents": 4500,
        "duration": "45 minutes",
        "description": "Professional haircut and styling."
    },
    {
        "id": 2,
        "name": "Men's Haircut",
        "category": "Haircuts",
        "price_cents": 3000,
        "duration": "30 minutes",
        "description": "Classic haircut and finishing."
    },
    {
        "id": 3,
        "name": "Hair Coloring",
        "category": "Color",
        "price_cents": 8500,
        "duration": "90 minutes",
        "description": "Professional hair coloring service."
    },
    {
        "id": 4,
        "name": "Highlights",
        "category": "Color",
        "price_cents": 12000,
        "duration": "120 minutes",
        "description": "Beautiful customized highlights."
    },
    {
        "id": 5,
        "name": "Deep Conditioning",
        "category": "Treatments",
        "price_cents": 4000,
        "duration": "30 minutes",
        "description": "Deep conditioning hair treatment."
    },
    {
        "id": 6,
        "name": "Blowout",
        "category": "Styling",
        "price_cents": 3500,
        "duration": "45 minutes",
        "description": "Professional wash and blowout."
    }
]

# Staff calendar sample appointments
SAMPLE_APPOINTMENTS = [
    {
        "customer": "Maria Lopez",
        "service": "Women's Haircut",
        "date": "2026-12-08",
        "time": "10:00 AM",
        "stylist": "Sofia"
    },
    {
        "customer": "James Brown",
        "service": "Men's Haircut",
        "date": "2026-12-08",
        "time": "11:00 AM",
        "stylist": "Daniel"
    },
    {
        "customer": "Ana Garcia",
        "service": "Hair Coloring",
        "date": "2026-12-09",
        "time": "1:00 PM",
        "stylist": "Sofia"
    }
]

# Appointment history
SAMPLE_HISTORY = [
    {
        "customer": "Maria Lopez",
        "service": "Women's Haircut",
        "date": "2026-12-01",
        "status": "Completed"
    },
    {
        "customer": "James Brown",
        "service": "Men's Haircut",
        "date": "2026-12-02",
        "status": "Completed"
    },
    {
        "customer": "Ana Garcia",
        "service": "Highlights",
        "date": "2026-12-03",
        "status": "Completed"
    }
]


# HOME PAGE
@app.route("/")
def index():
    return render_template("index.html")


# SERVICES PAGE

@app.route("/services")
def services():
    database = db.get_db()
    services = database.execute(
        "SELECT * FROM services WHERE active = 1 ORDER BY name"
    ).fetchall()

    return render_template("services.html", services=services)



# SERVICE DETAIL PAGE
@app.route("/services/<int:service_id>")
def service_detail(service_id):
    service = next(
        (s for s in SAMPLE_SERVICES if s["id"] == service_id),
        None
    )

    if service is None:
        abort(404)

    return render_template(
        "service_detail.html",
        service=service
    )


# BOOK APPOINTMENT PAGE
@app.route("/book")
def book():
    return render_template(
        "book.html",
        services=SAMPLE_SERVICES
    )


# STAFF CALENDAR PAGE
@app.route("/calendar")
def calendar():
    return render_template(
        "calendar.html",
        appointments=SAMPLE_APPOINTMENTS
    )


# APPOINTMENT HISTORY PAGE
@app.route("/appointments")
def appointments():
    return render_template(
        "appointments.html",
        appointments=SAMPLE_HISTORY
    )


if __name__ == "__main__":
    app.run(debug=True)
