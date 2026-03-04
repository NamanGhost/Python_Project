# data.py
# Stores rainfall data for 12 months (in mm)

def get_rainfall_data():
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    rainfall = [45, 30, 25, 20, 35, 120, 250, 230, 180, 90, 60, 50]

    return months, rainfall