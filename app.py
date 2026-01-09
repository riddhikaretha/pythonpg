from flask import Flask, render_template, request, redirect, url_for, flash
import random

app = Flask(__name__)
app.secret_key = "comfortstay_secret"

# ================= DATA =================

# Sample motivational quotes
quotes = [
    "Take a deep breath – you're doing great!",
    "Your mind deserves calm and peace.",
    "Relax. Slow down. You are enough.",
    "Good things take time – stay patient.",
]

# Sample rooms data
rooms_data = [
    {
        "name": "Single Room",
        "price": 8000,
        "amenities": ["Wi-Fi", "AC", "Attached Bathroom"],
        "image": "hero1.jpg"
    },
    {
        "name": "Double Room",
        "price": 12000,
        "amenities": ["Wi-Fi", "AC", "Attached Bathroom", "Balcony"],
        "image": "hero2.jpg"
    },
    {
        "name": "Deluxe Room",
        "price": 15000,
        "amenities": ["Wi-Fi", "AC", "Attached Bathroom", "Balcony", "TV"],
        "image": "hero.jpg"
    },
    {
        "name": "Economy Room",
        "price": 5000,
        "amenities": ["Wi-Fi", "Attached Bathroom"],
        "image": "hero3.jpg"
    }
]

# Separate AC and Non-AC rooms
ac_rooms_data = [room for room in rooms_data if "AC" in room["amenities"]]
nonac_rooms_data = [room for room in rooms_data if "AC" not in room["amenities"]]

# ================= ROUTES =================

@app.route("/")
def home():
    quote = random.choice(quotes)
    return render_template("index.html", quote=quote)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/rooms")
def rooms():
    return render_template("rooms.html")


@app.route("/rooms/ac")
def ac_rooms():
    return render_template("ac-rooms.html", rooms=ac_rooms_data)


@app.route("/rooms/nonac")
def nonac_rooms():
    return render_template("nonac-rooms.html", rooms=nonac_rooms_data)


@app.route("/girls")
def girls_pg():
    return render_template("girls_pg.html")


@app.route("/boys")
def boys_pg():
    return render_template("boys_pg.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")

# ================= AUTH =================

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        # Temporary login check
        if email == "admin@comfortstay.com" and password == "1234":
            flash("Login successful!", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid email or password", "danger")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            flash("Passwords do not match!", "danger")
            return redirect(url_for("register"))

        # Later: Save user to database
        flash("Registration successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("registration.html")

# ================= RUN =================

if __name__ == "__main__":
    app.run(debug=True)
