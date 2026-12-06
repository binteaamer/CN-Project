import pandas as pd

df = pd.read_csv("results/tcp_matrix_results.csv")

summary = df.groupby(
    ["algorithm", "rtt_ms", "buffer_multiplier"]
).agg(
    repetitions=("repetition", "count"),

    avg_receiver_throughput=("receiver_throughput_mbps", "mean"),
    std_receiver_throughput=("receiver_throughput_mbps", "std"),

    avg_sender_throughput=("sender_throughput_mbps", "mean"),
    std_sender_throughput=("sender_throughput_mbps", "std"),

    avg_retransmissions=("retransmissions", "mean"),
    std_retransmissions=("retransmissions", "std")
).reset_index()

summary = summary.round(3)

print("\n==========================================")
print("TCP CONGESTION CONTROL - RESULTS ANALYSIS")
print("==========================================")

print("\nAVERAGE AND STANDARD DEVIATION:\n")
print(summary.to_string(index=False))

summary.to_csv(
    "results/average_results_with_std.csv",
    index=False
)

print("\nAnalysis completed successfully!")
print("Saved: results/average_results_with_std.csv")
