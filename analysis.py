# analysis.py
import matplotlib.pyplot as plt

def analyze_rainfall(months, rainfall):
    total = sum(rainfall)
    average = total / len(rainfall)
    maximum = max(rainfall)
    minimum = min(rainfall)

    print("Total Rainfall:", total, "mm")
    print("Average Rainfall:", average, "mm")
    print("Maximum Rainfall:", maximum, "mm")
    print("Minimum Rainfall:", minimum, "mm")

def plot_rainfall(months, rainfall):
    plt.figure(figsize=(10,5))
    plt.plot(months, rainfall, marker='o')
    plt.title("Mharastra Monthly Rainfall Data")
    plt.xlabel("Months")
    plt.ylabel("Rainfall (mm)")
    plt.grid(True)
    plt.show()
