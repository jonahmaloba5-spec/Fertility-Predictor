from flask import Flask, render_template, request
from datetime import datetime, timedelta
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        start_date_str = request.form.get("start_date")
        cycle_length_str = request.form.get("cycle_length")

        # NEW: Optional STM inputs
        bbt = request.form.get("bbt")  # Basal Body Temperature
        mucus = request.form.get("mucus")  # Mucus category: dry, sticky, creamy, or stretchy

        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
            cycle_length = int(cycle_length_str)

            if cycle_length < 20 or cycle_length > 40:
                result = "Cycle length should be between 20 and 40 days."
            else:
                fertile_start_day = cycle_length // 2 - 4
                fertile_end_day = cycle_length // 2 + 1

                result = []

                for i in range(30):
                    current_date = start_date + timedelta(days=i)
                    day_of_cycle = (current_date - start_date).days % cycle_length + 1

                    if fertile_start_day <= day_of_cycle <= fertile_end_day:
                        fertility_level = "More Fertile"
                    elif fertile_start_day - 3 <= day_of_cycle < fertile_start_day or \
                         fertile_end_day < day_of_cycle <= fertile_end_day + 3:
                        fertility_level = "Medium Fertile"
                    else:
                        fertility_level = "Less Fertile"

                    # --- STM LOGIC ADDED HERE ---
                    # These are lightweight adjustments using optional tracking data

                    stm_note = None  # Extra insight

                    if bbt:
                        try:
                            bbt_value = float(bbt)
                            # Very simple temp-based signal (non-medical)
                            if bbt_value > 37.0:
                                stm_note = "Temperature shift detected"
                        except ValueError:
                            stm_note = "BBT input invalid"

                    if mucus:
                        if mucus.lower() in ["creamy", "stretchy"]:
                            stm_note = "Fertile mucus pattern observed"

                    result.append({
                        "date": current_date.strftime("%Y-%m-%d"),
                        "day": day_of_cycle,
                        "level": fertility_level,
                        "stm": stm_note  # Visible in result table
                    })

        except ValueError:
            result = "Invalid input. Please check the date format and cycle length."

    return render_template("index.html", result=result)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
    
