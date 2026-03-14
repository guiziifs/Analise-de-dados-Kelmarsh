import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# dados
data = {
    "T1": [85.22, 201.79, 96.8, 30.69],
    "T2": [99.97, 90.21, 96.9, 7.42],
    "T3": [159.78, 137.31, 103.3, 7.93],
    "T4": [84.06, 113.21, 97.96, 8.85],
    "T5": [345.04, 350.41, 103.42, 30.34],
    "T6": [684.08, 251.5, 97.11, 36.44]
}

categories = [
    "Scheduled maintenance",
    "Forced outage",
    "Requested shutdown",
    "OES"
]

# Top 3 causas de indisponibilidade por turbina
for turbine, values in data.items():
    df = pd.DataFrame({
        "category": categories,
        "hours": values
    })
    
    df_sorted = df.sort_values("hours", ascending=False)
    
    top3 = df_sorted.head(3)
    
    print(f"\nTop 3 indisponibilidades - {turbine}:")
    for idx, row in top3.iterrows():
        print(f"  {row['category']}: {row['hours']} horas")

# --------- PARETO POR TURBINA ---------

fig, axes = plt.subplots(2, 3, figsize=(16,8))
axes = axes.flatten()

for i, (turbine, values) in enumerate(data.items()):

    df = pd.DataFrame({
        "category": categories,
        "hours": values
    })

    df = df.sort_values("hours", ascending=False)

    df["cum_percentage"] = df["hours"].cumsum() / df["hours"].sum() * 100

    ax = axes[i]

    # barras
    ax.bar(df["category"], df["hours"], color="slategrey")

    # linha acumulada
    ax2 = ax.twinx()
    ax2.plot(
        df["category"],
        df["cum_percentage"],
        marker="o",
        color="darkred",
        linewidth=2
    )

    ax2.set_ylim(0, 100)

    ax.set_title(f"Pareto - {turbine}")
    ax.set_ylabel("Downtime (hours)")
    ax2.set_ylabel("Cumulative %", color="darkred")

    ax.tick_params(axis='x', rotation=45)
    ax2.tick_params(axis='y', colors="darkred")

plt.tight_layout()
plt.show()


# --------- PARETO GERAL DO PARQUE ---------

total = np.sum(list(data.values()), axis=0)

df_total = pd.DataFrame({
    "category": categories,
    "hours": total
})

df_total = df_total.sort_values("hours", ascending=False)

df_total["cum_percentage"] = df_total["hours"].cumsum() / df_total["hours"].sum() * 100


plt.figure(figsize=(8,5))

plt.bar(df_total["category"], df_total["hours"], color="slategrey")

ax2 = plt.gca().twinx()
ax2.plot(
    df_total["category"],
    df_total["cum_percentage"],
    marker="o",
    color="darkred",
    linewidth=2
)

ax2.set_ylim(0, 100)

plt.title("Pareto - All Turbines")
plt.ylabel("Total Downtime (hours)")
ax2.set_ylabel("Cumulative %", color="darkred")

plt.xticks(rotation=45)
ax2.tick_params(axis='y', colors="darkred")

plt.tight_layout()
plt.show()