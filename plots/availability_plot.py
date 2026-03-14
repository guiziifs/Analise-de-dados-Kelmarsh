import matplotlib.pyplot as plt
import numpy as np

years = [2019, 2020, 2021]

# disponibilidade   |  T1  |  T2  |  T3  |  T4  |  T5  |  T6  |
availability_2019 = [99.39, 99.34, 99.33, 99.38, 99.52, 99.78]
availability_2020 = [99.01, 98.82, 98.91, 98.93, 99.49, 99.23]
availability_2021 = [98.32, 99.64, 98.37, 99.44, 93.05, 91.32]

plt.figure(figsize=(9,5))

for i in range(6):

    turbine_data = [
        availability_2019[i],
        availability_2020[i],
        availability_2021[i]
    ]

    plt.plot(
        years,
        turbine_data,
        marker='o',
        linewidth=2,
        label=f"T{i+1}"
    )

plt.xlabel("Year")
plt.ylabel("Availability (%)")
plt.title("Wind Turbine Availability Over Time")

plt.xticks(years)

# calcular limite inferior dinamicamente
all_values = availability_2019 + availability_2020 + availability_2021
ymin = min(all_values) - 0.5

plt.ylim(ymin, 100)

ax = plt.gca()

# ticks principais
ax.set_yticks(np.arange(np.floor(ymin), 101, 1))

# ticks secundários
ax.set_yticks(np.arange(np.floor(ymin), 100.1, 0.1), minor=True)

# grids
ax.grid(which='major', axis='y', linestyle='--', alpha=0.4)
ax.grid(which='minor', axis='y', linestyle=':', alpha=0.25)

# suavizar eixos
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_alpha(0.3)
ax.spines['bottom'].set_alpha(0.3)

# legenda fora
plt.legend(
    title="Turbines",
    bbox_to_anchor=(1.02, 1),
    loc='upper left'
)

plt.tight_layout()

plt.show()