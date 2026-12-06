# Comparative Analysis of TCP Congestion Control Algorithms: Reno, CUBIC and BBR

![Platform: Ubuntu 24.04](https://img.shields.io/badge/Platform-Ubuntu%2024.04-e95420)
![Emulator: Mininet](https://img.shields.io/badge/Emulator-Mininet-2da44e)
![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab)
![Algorithms: Reno, CUBIC, BBR](https://img.shields.io/badge/Algorithms-Reno%20%7C%20CUBIC%20%7C%20BBR-8250df)

This project is an experimental performance comparison of three widely used Transmission Control Protocol (TCP) congestion control algorithms: TCP Reno, TCP CUBIC and TCP Bottleneck Bandwidth and Round-trip propagation time (BBR). The algorithms run on real Linux TCP stacks inside a Mininet-emulated dumbbell topology and are compared on throughput, retransmissions, congestion window (CWND), round-trip time (RTT), bufferbloat and bandwidth fairness.

## Highlights

- **81 controlled experiments** across 27 configurations (3 algorithms, 3 RTTs, 3 buffer sizes, 3 repetitions each).
- **Statistical validation** of repeated runs using sample standard deviation.
- **1,761 CWND and RTT samples** collected at roughly 50 ms intervals using `ss`.
- **Fairness analysis** of same-algorithm and mixed-algorithm flows under equal and unequal RTTs, using Jain's Fairness Index.
- **Bufferbloat study** showing how bottleneck buffer size inflates delay under load.
- **Packet-level inspection** with `tcpdump`, Wireshark and TShark.
- **Automated pipeline** from experiment execution to CSV results, Pandas analysis and Matplotlib graphs.

## Skills Demonstrated

| Area                    | Details                                                                  |
| ----------------------- | ------------------------------------------------------------------------ |
| Network emulation       | Mininet, Open vSwitch, `tc` / `netem`, routed multi-hop topology design   |
| Traffic measurement     | `iperf3`, `ss`, ICMP ping, `tcpdump`, Wireshark, TShark                   |
| Data analysis           | Python, Pandas, sample standard deviation, Jain's Fairness Index          |
| Visualization           | Matplotlib                                                               |
| Experiment design       | Parameter matrices, repetitions, controlled variables, stated limitations |

## Network Topology

A routed dumbbell topology with four hosts, two routers, two switches and a shared 10 Mbps bottleneck link, so that multiple TCP flows compete for limited bandwidth.

```mermaid
flowchart LR
    h1["h1<br/>10.0.1.10"] --- s1((s1))
    h2["h2<br/>10.0.1.11"] --- s1
    s1 --- r1["r1<br/>10.0.1.1 / 10.0.2.1"]
    r1 <==>|"Bottleneck: 10 Mbps"| r2["r2<br/>10.0.2.2 / 10.0.3.1"]
    r2 --- s2((s2))
    s2 --- h3["h3<br/>10.0.3.10"]
    s2 --- h4["h4<br/>10.0.3.11"]

    classDef host fill:#e8f1fb,stroke:#1f6feb,color:#0b2e5c;
    classDef router fill:#fff4e5,stroke:#d9822b,color:#5c3300;
    classDef switch fill:#e9f7ef,stroke:#2da44e,color:#0b3d1f;
    class h1,h2,h3,h4 host;
    class r1,r2 router;
    class s1,s2 switch;
```

| Parameter             | Configuration        |
| --------------------- | -------------------- |
| Bottleneck bandwidth  | 10 Mbps              |
| Access link bandwidth | 100 Mbps             |
| RTT configurations    | 20 ms, 50 ms, 100 ms |
| Buffer multipliers    | 0.5x, 1x, 2x BDP     |
| Packet size           | 1500 bytes           |

Buffer sizes are derived from the Bandwidth-Delay Product (BDP). For a 10 Mbps bottleneck at 100 ms RTT, the BDP is 125,000 bytes, giving queue sizes of 42, 83 and 167 packets for 0.5x, 1x and 2x BDP.

## Experiments

| Experiment                         | Description                                                                                                  |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Main TCP comparison                | Reno, CUBIC and BBR under varying RTT and buffer size; sender and receiver throughput and retransmissions    |
| Statistical consistency            | Mean and sample standard deviation across three repetitions per configuration                                 |
| CWND and RTT time series           | 30-second runs at 100 ms RTT and 1x BDP, sampled with `ss` approximately every 50 ms                          |
| Same-algorithm fairness            | Two competing flows per algorithm; Jain's Fairness Index                                                      |
| Mixed-algorithm fairness           | Reno / CUBIC, Reno / BBR and CUBIC / BBR under equal and unequal RTT (extra 25 ms `netem` delay per endpoint on Flow 2) |
| Bufferbloat                        | Idle versus loaded ICMP RTT for Reno at 0.5x, 1x and 2x BDP                                                   |
| Tahoe vs Reno simulation           | Educational Python simulation of slow start, fast retransmit and fast recovery                                |

## Key Results

### Throughput and Consistency

Receiver throughput generally ranged from approximately 8.2 Mbps to 9.3 Mbps across the 27 configurations. CUBIC showed the lowest average standard deviation across repetitions.

| Algorithm | Average Standard Deviation of Receiver Throughput (Mbps) |
| --------- | -------------------------------------------------------- |
| Reno      | 0.069                                                    |
| CUBIC     | 0.047                                                    |
| BBR       | 0.059                                                    |

![Throughput comparison of Reno, CUBIC and BBR](plots/throughput_comparison.png)

*Figure 1: Throughput comparison of Reno, CUBIC and BBR.*

![Congestion window over time for Reno, CUBIC and BBR](plots/cwnd_vs_time.png)

*Figure 2: Congestion window over time at 100 ms RTT and 1x BDP.*

### Fairness

Average Jain's Fairness Index for two competing flows of the same algorithm (a value closer to 1 indicates a more equal bandwidth split):

| Algorithm | Average Jain's Fairness Index |
| --------- | ----------------------------- |
| Reno      | 0.9733                        |
| CUBIC     | 0.9383                        |
| BBR       | 0.9944                        |

Mixed-algorithm results under equal and unequal RTT:

| Algorithm Pair | Equal RTT: Fairness | Unequal RTT: Fairness | Equal RTT: Throughput (Mbps) | Unequal RTT: Throughput (Mbps) | Equal RTT: Retransmissions | Unequal RTT: Retransmissions |
| -------------- | ------------------- | --------------------- | ---------------------------- | ------------------------------ | -------------------------- | ---------------------------- |
| CUBIC / BBR    | 0.9954              | 0.9286                | 7.4950                       | 7.0187                         | 238.67                     | 489.67                       |
| Reno / BBR     | 0.9528              | 0.9968                | 7.1290                       | 7.6125                         | 245.00                     | 405.25                       |
| Reno / CUBIC   | 0.9497              | 0.9720                | 7.7300                       | 7.4177                         | 242.00                     | 304.00                       |

- Fairness fell for CUBIC / BBR and rose for Reno / BBR and Reno / CUBIC under unequal RTT, so the effect of RTT asymmetry depends on the algorithm pair.
- All three pairs showed higher average retransmissions under unequal RTT.

![Jain's Fairness Index for mixed-algorithm flows](plots/fairness_extended_jain.png)

*Figure 3: Jain's Fairness Index for mixed-algorithm flows.*

### Bufferbloat

| Buffer Size | Queue Size (packets) | Average Baseline RTT (ms) | Average Loaded RTT (ms) | Additional Delay (ms) |
| ----------- | -------------------- | ------------------------- | ----------------------- | --------------------- |
| 0.5x BDP    | 42                   | 102.30                    | 115.85                  | 13.55                 |
| 1x BDP      | 83                   | 105.87                    | 178.92                  | 73.06                 |
| 2x BDP      | 167                  | 102.99                    | 339.47                  | 236.48                |

Larger buffers did not improve throughput and substantially increased latency under sustained traffic: additional delay grew from 13.55 ms at 0.5x BDP to 236.48 ms at 2x BDP.

![Additional delay versus buffer size](plots/bufferbloat_delay.png)

*Figure 4: Additional delay as a function of bottleneck buffer size.*

![Congestion window behavior of TCP Tahoe and TCP Reno](plots/tahoe_vs_reno.png)

*Figure 5: Tahoe vs Reno congestion window behavior in the educational simulation.*

## Quick Start

Requires Ubuntu 24.04 (or a compatible Linux system) with Mininet, Open vSwitch, `iperf3`, `tcpdump`, TShark, Python 3, Pandas and Matplotlib. BBR must be enabled in the kernel (`sudo modprobe tcp_bbr`).

```bash
# Run the main experiment matrix (requires root for Mininet)
sudo python3 -m measurement.run_experiment

# Analyze results and generate graphs
python3 analysis/analyze_results.py
python3 analysis/plot_results.py
```

> [!NOTE]
> Mininet scripts run with `sudo python3` using the system Python. Analysis scripts run inside the activated virtual environment. The other experiments are run from `measurement/` in the same way (`collect_cwnd_rtt`, `competing_flows`, `collect_bufferbloat`).

## Repository Structure

```text
cn-tcp-lab/
├── topology/       Dumbbell topology definition
├── measurement/    Experiment runners (main matrix, CWND/RTT, competing flows, bufferbloat)
├── simulator/      Tahoe vs Reno educational simulation
├── analysis/       Statistical analysis and plotting scripts
├── results/        CSV datasets
├── plots/          Generated graphs
├── captures/       Diagnostic packet captures (.pcap, .pcapng)
└── README.md
```

## Limitations

> [!WARNING]
> Results are specific to the tested emulated environment and configurations.

- Experiments run in a virtualized Mininet environment, not a physical network, so results may vary between runs due to scheduling, virtualization and emulation overhead.
- Fairness results for same-algorithm flows cover one RTT and buffer configuration with three repetitions each.
- Mixed-algorithm fairness contains 20 measurements; Reno / BBR has four per RTT condition and the other pairs have three.
- Bufferbloat delay is estimated from the difference between loaded and idle ICMP RTT. It is not a direct measurement of queue residence time, and it uses TCP Reno only.
- Packet captures are diagnostic examples and do not cover all 81 experiments.
- The Tahoe vs Reno simulation is a simplified educational model, not a packet-level implementation.
