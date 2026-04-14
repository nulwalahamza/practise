import fastf1
from fastf1 import plotting
from matplotlib import pyplot as plt
import os

# ---- SETUP ----
os.makedirs('cache', exist_ok=True)
fastf1.Cache.enable_cache('cache')
plotting.setup_mpl()

# ---- LOAD PRACTICE SESSION (change FP1 to FP2 or FP3 as needed) ----
session = fastf1.get_session(2026, 'China', 'FP1')
session.load()

# ---- 1. FASTEST LAPS PER DRIVER ----
fastest_laps = session.laps.pick_quicklaps().groupby('Driver')['LapTime'].min().sort_values()
print("Fastest Laps:\n", fastest_laps)

# ---- 2. LONG RUN PACE (Lap time over distance) ----
drivers = ['HAM', 'LEC', 'NOR']

fig, ax = plt.subplots(figsize=(14, 6))
for driver in drivers:
    laps = session.laps.pick_driver(driver).pick_quicklaps()
    laps['LapTime(s)'] = laps['LapTime'].dt.total_seconds()
    ax.plot(laps['LapNumber'], laps['LapTime(s)'], label=driver, marker='o')

ax.set_xlabel('Lap Number')
ax.set_ylabel('Lap Time (s)')
ax.set_title('2026 China FP1 - Long Run Pace')
ax.legend()
plt.tight_layout()
plt.show()

# ---- 3. SPEED COMPARISON ON TRACK ----
lap_ver = session.laps.pick_driver('HAM').pick_fastest()
lap_lec = session.laps.pick_driver('LEC').pick_fastest()

tel_ver = lap_ham.get_car_data().add_distance()
tel_lec = lap_lec.get_car_data().add_distance()

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(tel_ham['Distance'], tel_ham['Speed'], label='HAM', color='blue')
ax.plot(tel_lec['Distance'], tel_lec['Speed'], label='LEC', color='red')
ax.set_xlabel('Distance (m)')
ax.set_ylabel('Speed (km/h)')
ax.set_title('2026 China FP1 - Speed Comparison')
ax.legend()
plt.tight_layout()
plt.show()

# ---- 4. GEAR MAP ON TRACK ----
lap = session.laps.pick_driver('HAM').pick_fastest()
tel = lap.get_telemetry()

fig, ax = plt.subplots(figsize=(10, 8))
sc = ax.scatter(tel['X'], tel['Y'], c=tel['nGear'], cmap='plasma', s=5)
plt.colorbar(sc, label='Gear')
ax.set_title('HAM Gear Map - China FP1 2026')
ax.axis('off')
plt.tight_layout()
plt.show()

# ---- 5. TYRE COMPOUND USAGE ----
laps = session.laps.pick_quicklaps()
compound_counts = laps.groupby(['Driver', 'Compound']).size().unstack(fill_value=0)
print("\nTyre Compound Usage:\n", compound_counts)