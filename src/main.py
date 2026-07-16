from loader import (
    load_battery,
    get_cycles,
    summarize_cycles,
    get_discharge_capacity
)

import matplotlib.pyplot as plt

battery = load_battery("data/nasa/B0005.mat")

cycles = get_cycles(battery, "B0005")

print(f"Número de ciclos: {cycles.shape[1]}")

df_cycles = summarize_cycles(cycles)

print(df_cycles.head())

print("\nTipos de ciclos:")
print(df_cycles["type"].value_counts())

capacity_df = get_discharge_capacity(cycles)

print("\nPrimeiras capacidades:")
print(capacity_df.head())

plt.figure(figsize=(12,6))

plt.plot(
    capacity_df["cycle"],
    capacity_df["capacity"],
    linewidth=2
)

plt.title("Battery Capacity Degradation")
plt.xlabel("Cycle")
plt.ylabel("Capacity (Ah)")
plt.grid(True)

plt.show()