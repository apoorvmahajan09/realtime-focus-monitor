import time
import pandas as pd
import matplotlib.pyplot as plt
import os

class SessionLogger:
    def __init__(self):
        self.start_time = time.time()
        self.timestamps = []
        self.focus_percentages = []

        os.makedirs("logs", exist_ok=True)

    def log(self, focus_percent):
        elapsed = time.time() - self.start_time
        self.timestamps.append(elapsed)
        self.focus_percentages.append(focus_percent)

    def save(self):
        df = pd.DataFrame({
            "time_seconds": self.timestamps,
            "focus_percentage": self.focus_percentages
        })

        csv_path = "logs/session_focus.csv"
        plot_path = "logs/focus_plot.png"

        df.to_csv(csv_path, index=False)

        plt.figure(figsize=(8, 4))
        plt.plot(self.timestamps, self.focus_percentages, color="blue")
        plt.xlabel("Time (seconds)")
        plt.ylabel("Focus Percentage")
        plt.title("Focus Over Time")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(plot_path)
        plt.show()

        print(f"[INFO] Session data saved to {csv_path}")
        print(f"[INFO] Focus graph saved to {plot_path}")
