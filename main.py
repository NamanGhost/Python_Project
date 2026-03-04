# main.py
from data import get_rainfall_data
from analysis import analyze_rainfall, plot_rainfall

def main():
    months, rainfall = get_rainfall_data()

    print("Rainfall Data Analysis\n")
    analyze_rainfall(months, rainfall)
    plot_rainfall(months, rainfall)

if __name__ == "__main__":
    main()