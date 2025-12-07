from flask import Flask, render_template, request
from datetime import datetime, timedelta

# Initialize Flask app
app = Flask(__name__)

# Home page route
@app.route("/", methods=["GET", "POST"])
def index():
    result = None  # Will hold fertility predictions or error message

    if request.method == "POST":
        start_date_str = request.form.get("start_date")
        cycle_length_str = request.form.get("cycle_length")

        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
            cycle_length = int(cycle_length_str)

            # Validate cycle length
            if cycle_length < 20 or cycle_length > 40:
                result = "Cycle length should be between 20 and 40 days."
            else:
                fertile_start_day = cycle_length // 2 - 4
                fertile_end_day = cycle_length // 2 + 1

                result = []  # List to store results for 30 days

                for i in range(30):
                    current_date = start_date + timedelta(days=i)
                    day_of_cycle = (current_date - start_date).days % cycle_length + 1

                    # Determine fertility level
                    if fertile_start_day <= day_of_cycle <= fertile_end_day:
                        fertility_level = "More Fertile"
                    elif fertile_start_day - 3 <= day_of_cycle < fertile_start_day or \
                         fertile_end_day < day_of_cycle <= fertile_end_day + 3:
                        fertility_level = "Medium Fertile"
                    else:
                        fertility_level = "Less Fertile"

                    # Append dictionary with all braces and parentheses closed correctly
                    result.append({
                        "date": current_date.strftime("%Y-%m-%d"),
                        "day": day_of_cycle,
                        "level": fertility_level
                    })

        except ValueError:
            result = "Invalid input. Please check the date format and cycle length."

    # Render index.html with result data
    return render_template("index.html", result=result)

# About page route
@app.route("/about")
def about():
    return render_template("about.html")

# Run Flask app
if __name__ == "__main__":
    app.run(debug=True)
