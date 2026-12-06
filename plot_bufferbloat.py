import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/bufferbloat_results.csv")

summary = df.groupby("buffer_multiplier").agg(
    avg_delay=("additional_delay_ms", "mean"),
    std_delay=("additional_delay_ms", "std")
).reset_index()

plt.figure(figsize=(9, 5))

plt.bar(
    summary["buffer_multiplier"].astype(str) + " BDP",
    summary["avg_delay"],
    yerr=summary["std_delay"],
    capsize=5
)

plt.title("Effect of Buffer Size on Additional Network Delay")
plt.xlabel("Buffer Size")
plt.ylabel("Additional Delay (ms)")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("plots/bufferbloat_delay.png", dpi=300)
plt.show()
