
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 1. PROJECT PATHS

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "dataset" / "books_dataset.csv"

OUTPUT_DIR = BASE_DIR / "visualizations"
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

print("\n===== DATA VISUALIZATION PROJECT =====")

# 2. LOAD DATA

df = pd.read_csv(DATA_PATH)

print("\nDataset Loaded Successfully!")
print("\nDataset Preview:")
print(df.head())

# 3. DATA CLEANING

df["Price (£)"] = pd.to_numeric(
    df["Price (£)"].astype(str).str.replace(
        r"[^\d.]", "", regex=True
    ),
    errors="coerce"
)

df["Rating"] = pd.to_numeric(
    df["Rating"].astype(str).str.extract(
        r"(\d+)", expand=False
    ),
    errors="coerce"
)

df = df.dropna(subset=["Price (£)", "Rating"])

print("\nData Cleaning Completed!")

# 4. BASIC ANALYSIS

print("\n===== BASIC STATISTICS =====")

print("Total Books:", len(df))
print("Average Price:", round(df["Price (£)"].mean(), 2))
print("Maximum Price:", df["Price (£)"].max())
print("Minimum Price:", df["Price (£)"].min())
print("Average Rating:", round(df["Rating"].mean(), 2))

# 5. PRICE DISTRIBUTION

plt.figure(figsize=(9, 5))

sns.histplot(df["Price (£)"], bins=20, kde=True)

plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "price_distribution.png", dpi=300)
plt.close()

# 6. RATING ANALYSIS

rating_counts = df["Rating"].value_counts().sort_index()

plt.figure(figsize=(8, 5))

sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values
)

plt.title("Number of Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "rating_analysis.png", dpi=300)
plt.close()

# 7. AVERAGE PRICE BY RATING

avg_price = df.groupby("Rating")["Price (£)"].mean()

plt.figure(figsize=(8, 5))

sns.barplot(
    x=avg_price.index,
    y=avg_price.values
)

plt.title("Average Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price (£)")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "average_price_by_rating.png", dpi=300)
plt.close()

# 8. AVAILABILITY ANALYSIS

availability = df["Availability"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    availability.values,
    labels=availability.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Book Availability Distribution")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "availability.png", dpi=300)
plt.close()


# 9. PROFESSIONAL DASHBOARD

fig = plt.figure(figsize=(16, 12))

fig.suptitle(
    "BOOKS DATA ANALYSIS DASHBOARD",
    fontsize=22,
    fontweight="bold",
    y=0.98
)

# KPI CARDS
total_books = len(df)
average_price = df["Price (£)"].mean()
average_rating = df["Rating"].mean()

kpis = [
    ("TOTAL BOOKS", f"{total_books}"),
    ("AVERAGE PRICE", f"£{average_price:.2f}"),
    ("AVERAGE RATING", f"{average_rating:.2f}/5"),
]

for i, (label, value) in enumerate(kpis):
    ax = fig.add_axes([0.08 + i * 0.30, 0.79, 0.25, 0.12])
    ax.set_facecolor("#EAF0F8")
    ax.text(0.5, 0.65, value, ha="center",
            fontsize=22, fontweight="bold")
    ax.text(0.5, 0.25, label, ha="center",
            fontsize=11)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

# CHART 1: PRICE DISTRIBUTION

ax1 = fig.add_axes([0.08, 0.48, 0.38, 0.23])

sns.histplot(
    df["Price (£)"],
    bins=20,
    kde=True,
    ax=ax1
)

ax1.set_title("Book Price Distribution")
ax1.set_xlabel("Price (£)")
ax1.set_ylabel("Number of Books")

# CHART 2: RATING ANALYSIS

ax2 = fig.add_axes([0.56, 0.48, 0.36, 0.23])

bars = sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values,
    ax=ax2
)

for container in ax2.containers:
    ax2.bar_label(container, padding=3)

ax2.set_title("Books by Rating")
ax2.set_xlabel("Rating")
ax2.set_ylabel("Number of Books")

# CHART 3: AVERAGE PRICE BY RATING

ax3 = fig.add_axes([0.08, 0.12, 0.38, 0.23])

sns.barplot(
    x=avg_price.index,
    y=avg_price.values,
    ax=ax3
)

for container in ax3.containers:
    ax3.bar_label(container, fmt="£%.2f", padding=3)

ax3.set_title("Average Price by Rating")
ax3.set_xlabel("Rating")
ax3.set_ylabel("Average Price (£)")

# CHART 4: AVAILABILITY

ax4 = fig.add_axes([0.56, 0.12, 0.36, 0.23])

ax4.pie(
    availability.values,
    labels=availability.index,
    autopct="%1.1f%%",
    startangle=90
)

ax4.set_title("Book Availability")

# SAVE DASHBOARD

plt.savefig(
    OUTPUT_DIR / "dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Professional dashboard generated!")


# 10. INSIGHTS REPORT

with open(OUTPUT_DIR / "insights.txt", "w") as report:

    report.write("BOOK DATA ANALYSIS REPORT\n")
    report.write("=========================\n\n")

    report.write(f"Total Books: {len(df)}\n")

    report.write(
        f"Average Price: £{df['Price (£)'].mean():.2f}\n"
    )

    report.write(
        f"Maximum Price: £{df['Price (£)'].max():.2f}\n"
    )

    report.write(
        f"Minimum Price: £{df['Price (£)'].min():.2f}\n"
    )

    report.write(
        f"Average Rating: {df['Rating'].mean():.2f}\n"
    )

    report.write("\nRating Distribution:\n")
    report.write(rating_counts.to_string())

    report.write("\n\nAverage Price by Rating:\n")
    report.write(avg_price.to_string())

# 11. FINAL OUTPUT

print("\n===== PROJECT SUMMARY =====")
print("Total Books:", len(df))
print("Charts saved in:", OUTPUT_DIR)
print("\nAll visualizations generated successfully!")
print("PROJECT COMPLETED!")

