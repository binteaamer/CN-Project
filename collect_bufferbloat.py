import csv
import os
import re
import subprocess
import time

from mininet.log import setLogLevel

from measurement.run_experiment import (
    start_network,
    start_server,
    calculate_queue_size,
    SERVER_IP,
    SERVER_PORT,
    BOTTLENECK_BW
)


RTT_MS = 100
BUFFER_MULTIPLIERS = [0.5, 1.0, 2.0]
REPETITIONS = 3

DURATION = 20
ALGORITHM = "reno"

OUTPUT_FILE = "results/bufferbloat_results.csv"


def get_ping_results(output):

    match = re.search(
        r"= ([\d.]+)/([\d.]+)/([\d.]+)/([\d.]+) ms",
        output
    )

    if not match:
        raise RuntimeError("Could not read ping statistics:\n" + output)

    return {
        "min": float(match.group(1)),
        "avg": float(match.group(2)),
        "max": float(match.group(3))
    }


def measure_idle_rtt(h1):

    output = h1.cmd(
        "ping -c 10 -i 0.1 " + SERVER_IP
    )

    return get_ping_results(output)


def measure_loaded_rtt(h1):

    ping_process = h1.popen(
        [
            "ping",
            "-i", "0.1",
            "-w", str(DURATION + 2),
            SERVER_IP
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    time.sleep(1)

    iperf_process = h1.popen(
        [
            "iperf3",
            "-c", SERVER_IP,
            "-p", str(SERVER_PORT),
            "-t", str(DURATION)
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    iperf_output, _ = iperf_process.communicate(
        timeout=DURATION + 15
    )

    ping_output, _ = ping_process.communicate(timeout=10)

    if iperf_process.returncode != 0:
        raise RuntimeError("iperf3 failed:\n" + iperf_output)

    return get_ping_results(ping_output)


def main():

    os.makedirs("results", exist_ok=True)

    setLogLevel("warning")

    all_results = []

    for multiplier in BUFFER_MULTIPLIERS:

        queue_size = calculate_queue_size(
            RTT_MS,
            multiplier
        )

        print("\n================================")
        print("Buffer:", multiplier, "BDP")
        print("Queue size:", queue_size, "packets")
        print("================================")

        net = None

        try:

            net = start_network(RTT_MS, queue_size)

            h1 = net.get("h1")
            h3 = net.get("h3")

            if net.ping([h1, h3]) != 0:
                raise RuntimeError("Network connectivity failed.")

            h1.cmd(
                "sysctl -w net.ipv4.tcp_congestion_control="
                + ALGORITHM
            )

            start_server(h3)

            for repetition in range(1, REPETITIONS + 1):

                print("\nRepetition:", repetition)

                print("Measuring idle RTT...")

                baseline = measure_idle_rtt(h1)

                print("Baseline RTT:", baseline["avg"], "ms")

                time.sleep(2)

                print("Measuring RTT under TCP load...")

                loaded = measure_loaded_rtt(h1)

                additional_delay = (
                    loaded["avg"] - baseline["avg"]
                )

                result = {
                    "algorithm": ALGORITHM.upper(),
                    "rtt_ms": RTT_MS,
                    "buffer_multiplier": multiplier,
                    "queue_size": queue_size,
                    "repetition": repetition,
                    "baseline_avg_rtt_ms": baseline["avg"],
                    "loaded_avg_rtt_ms": loaded["avg"],
                    "additional_delay_ms": round(
                        additional_delay, 3
                    ),
                    "loaded_min_rtt_ms": loaded["min"],
                    "loaded_max_rtt_ms": loaded["max"]
                }

                all_results.append(result)

                print("Loaded RTT:", loaded["avg"], "ms")
                print(
                    "Additional delay:",
                    round(additional_delay, 3),
                    "ms"
                )

                time.sleep(2)

        finally:

            if net is not None:
                net.stop()

    if all_results:

        with open(OUTPUT_FILE, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=list(all_results[0].keys())
            )

            writer.writeheader()
            writer.writerows(all_results)

        print("\n================================")
        print("BUFFERBLOAT EXPERIMENT COMPLETE")
        print("================================")
        print("Total measurements:", len(all_results))
        print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
