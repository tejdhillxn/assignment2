#!/usr/bin/env python
# coding: utf-8

# ### HIT137 - Q2: Temperature Analysis

# In[2]:


import os
import pandas as pd
import numpy as np

class TemperatureAnalyzer:
    def __init__(self, base_path):
        self.base_path = base_path
        self.files = [f for f in os.listdir(base_path) if f.endswith(".csv")]
        self.months = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]
        self.seasons = {
            "Summer": ["December", "January", "February"],
            "Autumn": ["March", "April", "May"],
            "Winter": ["June", "July", "August"],
            "Spring": ["September", "October", "November"]
        }

    def read_data(self, filename):
        path = os.path.join(self.base_path, filename)
        return pd.read_csv(path)

    def compute_seasonal_averages(self, outfile="seasonal_averages.txt"):
        """Compute average temperature for each season and save results."""
        results = []
        for file in self.files:
            df = self.read_data(file)
            stn = df.loc[0, "STATION_NAME"]

            for season, months in self.seasons.items():
                avg_temp = df[months].mean(axis=1).mean()
                results.append((stn, season, avg_temp))

        with open(outfile, "w", encoding="utf-8") as f:
            for stn, season, avg in results:
                f.write(f"{stn} - {season} average: {avg:.2f}°C\n")

    def compute_largest_range(self, outfile="largest_range.txt"):
        """Find station with the largest annual temperature range."""
        results = []
        for file in self.files:
            df = self.read_data(file)
            stn = df.loc[0, "STATION_NAME"]

            tmax = df[self.months].max(axis=1).max()
            tmin = df[self.months].min(axis=1).min()
            trange = tmax - tmin
            results.append((stn, trange, tmax, tmin))

        # Sort by range descending
        results.sort(key=lambda x: x[1], reverse=True)

        with open(outfile, "w", encoding="utf-8") as f:
            for stn, trange, tmax, tmin in results:
                # Use ASCII arrow "->" instead of "→"
                f.write(f"{stn} -> Range {trange:.1f}C (Max {tmax:.1f}C, Min {tmin:.1f}C)\n")

    def compute_stability(self, outfile="stability.txt"):
        """Compute standard deviation of monthly averages (stability)."""
        results = []
        for file in self.files:
            df = self.read_data(file)
            stn = df.loc[0, "STATION_NAME"]

            monthly_means = df[self.months].mean()
            stability = monthly_means.std()
            results.append((stn, stability))

        results.sort(key=lambda x: x[1])  # smaller std = more stable

        with open(outfile, "w", encoding="utf-8") as f:
            for stn, stab in results:
                f.write(f"{stn} - Stability (std dev): {stab:.2f}\n")

    def run_all(self):
        """Run all analyses and save results."""
        self.compute_seasonal_averages()
        self.compute_largest_range()
        self.compute_stability()
        print("✅ Temperature analysis complete. Files written.")

# ----------------- RUN -----------------
if __name__ == "__main__":
    BASE_PATH = r"C:\Downloads\HIT137_Assignment 2\temperatures"
    analyzer = TemperatureAnalyzer(BASE_PATH)
    analyzer.run_all()


# In[ ]:




