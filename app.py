from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)

BOOKING_FILE = "bookings.json"


@app.route("/")
def calendar():
    return render_template("calendar.html")


@app.route("/add", methods=["GET", "POST"])
def add_booking():

    if request.method == "POST":

    total_price = request.form["total_price"]
    deposit = request.form["deposit"]

    total_price = int(total_price) if total_price else 0
    deposit = int(deposit) if deposit else 0

    remaining_payment = total_price - deposit

    booking = {
        "wedding_date": request.form["wedding_date"],
        "bride_name": request.form["bride_name"],
        "groom_name": request.form["groom_name"],
        "location": request.form["location"],

        "total_price": total_price,

        "photo_package": request.form["photo_package"],
        "photo_price": request.form["photo_price"],

        "video_package": request.form["video_package"],
        "video_price": request.form["video_price"],

        "deposit": deposit,
        "remaining_payment": remaining_payment,

        "bride_phone": request.form["bride_phone"],
        "groom_phone": request.form["groom_phone"],

        "comment": request.form["comment"]
    }

        try:
            with open(BOOKING_FILE, "r", encoding="utf-8") as f:
                bookings = json.load(f)
        except:
            bookings = []

        bookings.append(booking)

        with open(BOOKING_FILE, "w", encoding="utf-8") as f:
            json.dump(bookings, f, ensure_ascii=False, indent=4)

        return redirect("/")

    return render_template("add_booking.html")


if __name__ == "__main__":
    app.run(debug=True)