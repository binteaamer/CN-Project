# Comparative Analysis of TCP Congestion Control Algorithms: Reno, CUBIC and BBR

![Course: Computer Networks](https://img.shields.io/badge/Course-Computer%20Networks-1f6feb)
![Platform: Ubuntu 24.04](https://img.shields.io/badge/Platform-Ubuntu%2024.04-e95420)
![Emulator: Mininet](https://img.shields.io/badge/Emulator-Mininet-2da44e)
![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab)
![Algorithms: Reno, CUBIC, BBR](https://img.shields.io/badge/Algorithms-Reno%20%7C%20CUBIC%20%7C%20BBR-8250df)

This project presents an experimental performance comparison of three widely used Transmission Control Protocol (TCP) congestion control algorithms: TCP Reno, TCP CUBIC and TCP Bottleneck Bandwidth and Round-trip propagation time (BBR). The algorithms are evaluated in a Mininet-emulated dumbbell topology in terms of throughput, retransmissions, congestion window (CWND), round-trip time (RTT), bufferbloat and bandwidth fairness. The study is extended with competing-flow experiments, an analysis of unequal RTTs and bottleneck buffer capacity, and an educational simulation of TCP Tahoe and TCP Reno.

> [!NOTE]
> Sections marked with a disclosure arrow can be expanded or collapsed. Select a section title to open it.

## At a Glance

| Item                                   | Value                               |
| -------------------------------------- | ----------------------------------- |
| Main experiment matrix                 | 81 measurements, 27 configurations  |
| Repetitions per main configuration     | 3                                   |
| CWND and RTT time-series samples       | 1,761                               |
| Mixed-algorithm fairness measurements  | 20                                  |
| Bottleneck bandwidth                   | 10 Mbps                             |
| RTT configurations                     | 20 ms, 50 ms, 100 ms                |
| Buffer multipliers                     | 0.5x, 1x, 2x BDP                    |

---

## Table of Contents

- [Course and Author Details](#course-and-author-details)
- [Introduction and Background](#introduction-and-background)
- [Objectives](#objectives)
- [Network Topology and Architecture](#network-topology-and-architecture)
- [Tools and Technologies](#tools-and-technologies)
- [Prerequisites and Installation](#prerequisites-and-installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Experimental Methodology](#experimental-methodology)
- [Results and Analysis](#results-and-analysis)
- [Discussion and Observations](#discussion-and-observations)
- [Repository Structure](#repository-structure)
- [Limitations and Notes](#limitations-and-notes)
- [References](#references)
- [License and Acknowledgements](#license-and-acknowledgements)

---

## Course and Author Details

| Field               | Details           |
| ------------------- | ----------------- |
| Course              | Computer Networks |
| Course Code         | [TO BE FILLED]    |
| Institution         | [TO BE FILLED]    |
| Semester            | [TO BE FILLED]    |
| Instructor          | [TO BE FILLED]    |
| Author(s) and ID(s) | [TO BE FILLED]    |

---

## Introduction and Background

TCP congestion control regulates the rate at which a sender transmits data in order to avoid overloading the network. This project examines three algorithms that adopt different strategies:

- **TCP Reno:** a loss-based algorithm using slow start, congestion avoidance, fast retransmit and fast recovery.
- **TCP CUBIC:** a loss-based algorithm designed for high-bandwidth networks.
- **TCP BBR:** a model-based algorithm that estimates the bottleneck bandwidth and the round-trip propagation time.

The experiments use Mininet to provide a controlled network emulation environment. Linux TCP implementations generate real TCP traffic, while `iperf3`, socket statistics (`ss`) and packet captures provide the measurement data. Python, Pandas and Matplotlib are used for data processing, statistical analysis and visualization.

In addition to the main comparison, the project investigates:

- Competition between TCP flows using the same congestion control algorithm.
- Competition between flows using different congestion control algorithms.
- The effect of unequal RTTs on bandwidth distribution.
- The effect of bottleneck buffer capacity on network delay.
- The congestion control behavior of TCP Tahoe and TCP Reno through an educational simulation.

---

## Objectives

1. Compare TCP Reno, CUBIC and BBR under different network conditions.
2. Evaluate throughput under varying RTT and buffer configurations.
3. Analyze TCP retransmissions and congestion window behavior.
4. Investigate how buffer capacity affects network delay and bufferbloat.
5. Examine bandwidth fairness when multiple TCP flows share a bottleneck.
6. Study interactions between different congestion control algorithms.
7. Investigate the impact of unequal RTTs on competing TCP flows.
8. Analyze experimental consistency using statistical measures.
9. Demonstrate the differences between TCP Tahoe and TCP Reno.

---

## Network Topology and Architecture

The project uses a routed dumbbell topology consisting of four end hosts (`h1`, `h2`, `h3`, `h4`), two routers (`r1`, `r2`), two access switches (`s1`, `s2`) and a shared central bottleneck link connecting the routers. The two communication paths share the same bottleneck link, which allows multiple TCP flows to compete for limited bandwidth.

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

*Figure 1: Routed dumbbell topology. The link between `r1` and `r2` is the shared bottleneck.*

---

## Tools and Technologies

<details>
<summary><b>Show tools and their purpose</b></summary>

| Tool            | Purpose                                           |
| --------------- | ------------------------------------------------- |
| Ubuntu 24.04    | Operating system                                  |
| VirtualBox      | Virtual machine environment                       |
| Python 3        | Experiment automation and analysis                |
| Mininet         | Network emulation                                 |
| Open vSwitch    | Virtual network switching                         |
| Linux TCP stack | Real TCP congestion control                       |
| `iperf3`        | TCP traffic generation and throughput measurement |
| `ss`            | Congestion window and RTT monitoring              |
| `tc` / `netem`  | Network configuration and delay emulation         |
| `tcpdump`       | Packet capture                                    |
| Wireshark       | Packet inspection and visualization               |
| TShark          | Command-line packet analysis                      |
| Pandas          | Data processing and statistical analysis          |
| Matplotlib      | Graph generation                                  |

</details>

---

## Prerequisites and Installation

<details>
<summary><b>System requirements</b></summary>

- Ubuntu 24.04 or a compatible Linux environment.
- Python 3.
- Mininet.
- Open vSwitch.
- `iperf3`.
- `tcpdump`.
- TShark.
- Wireshark.
- Pandas.
- Matplotlib.

</details>

<details>
<summary><b>Installation steps</b></summary>

1. Install the system dependencies.

   ```bash
   sudo apt update
   sudo apt install mininet openvswitch-switch iperf3 tcpdump tshark wireshark python3-venv
   ```

2. Verify TCP congestion control support.

   ```bash
   sysctl net.ipv4.tcp_available_congestion_control
   ```

   The environment must support `reno`, `cubic` and `bbr`. If BBR is unavailable, load its kernel module:

   ```bash
   sudo modprobe tcp_bbr
   ```

3. Create and activate a Python virtual environment.

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install the Python dependencies.

   ```bash
   pip install pandas matplotlib
   ```

</details>

> [!IMPORTANT]
> Mininet uses the system Python installation. Mininet experiment scripts are therefore executed using `sudo python3`, while Python analysis scripts are executed inside the activated virtual environment.

---

## Usage

Run the following commands from the repository root.

<details>
<summary><b>Main TCP experiments and analysis</b></summary>

Run the main TCP experiments:

```bash
sudo python3 -m measurement.run_experiment
```

Perform the statistical analysis:

```bash
python3 analysis/analyze_results.py
```

Generate the main performance graphs:

```bash
python3 analysis/plot_results.py
```

</details>

<details>
<summary><b>CWND and RTT measurements</b></summary>

```bash
sudo python3 -m measurement.collect_cwnd_rtt
```

Generate the corresponding graphs:

```bash
python3 analysis/plot_cwnd_rtt.py
```

</details>

<details>
<summary><b>Same-algorithm and extended mixed-algorithm fairness analysis</b></summary>

Run the same-algorithm fairness experiments:

```bash
sudo python3 -m measurement.competing_flows
```

Generate the fairness graphs:

```bash
python3 analysis/plot_fairness.py
```

The extended mixed-algorithm experiment uses the competing-flow measurement implementation with its extended configuration. Generate the corresponding graphs:

```bash
python3 analysis/plot_fairness_extended.py
```

</details>

<details>
<summary><b>Bufferbloat experiments</b></summary>

```bash
sudo python3 -m measurement.collect_bufferbloat
```

Generate the bufferbloat graph:

```bash
python3 analysis/plot_bufferbloat.py
```

</details>

<details>
<summary><b>Tahoe vs Reno simulation</b></summary>

```bash
python3 simulator/tahoe_reno.py
```

</details>

---

## Configuration

### Topology Parameters

| Parameter             | Configuration        |
| --------------------- | -------------------- |
| Bottleneck bandwidth  | 10 Mbps              |
| Access link bandwidth | 100 Mbps             |
| RTT configurations    | 20 ms, 50 ms, 100 ms |
| Buffer multipliers    | 0.5x, 1x, 2x BDP     |
| Packet size           | 1500 bytes           |
| Number of end hosts   | 4                    |
| Number of routers     | 2                    |
| Number of switches    | 2                    |

### IP Addressing

| Device                      | IP Address  |
| --------------------------- | ----------- |
| `h1`                        | `10.0.1.10` |
| `h2`                        | `10.0.1.11` |
| `r1` (left interface)       | `10.0.1.1`  |
| `r1` (bottleneck interface) | `10.0.2.1`  |
| `r2` (bottleneck interface) | `10.0.2.2`  |
| `r2` (right interface)      | `10.0.3.1`  |
| `h3`                        | `10.0.3.10` |
| `h4`                        | `10.0.3.11` |

### Bandwidth-Delay Product and Queue Configuration

Buffer sizes are calculated using the Bandwidth-Delay Product (BDP):

$$BDP = Bandwidth \times RTT$$

The number of packets in the queue is estimated using:

$$\text{Queue Size} = \frac{BDP \times \text{Buffer Multiplier}}{\text{Packet Size}}$$

For a 10 Mbps bottleneck and a 100 ms RTT:

$$BDP = \frac{10{,}000{,}000 \times 0.1}{8} = 125{,}000\ \text{bytes}$$

Using a packet size of 1500 bytes:

| Buffer Configuration | Queue Size (packets) |
| -------------------- | -------------------- |
| 0.5x BDP             | 42                   |
| 1x BDP               | 83                   |
| 2x BDP               | 167                  |

---

## Experimental Methodology

The experiments follow a common workflow from topology emulation to visualization.

```mermaid
flowchart LR
    A["Mininet dumbbell topology"] --> B["Experiments<br/>iperf3, ss, ping, tcpdump"]
    B --> C["CSV results"]
    C --> D["Pandas analysis"]
    D --> E["Matplotlib graphs"]

    classDef step fill:#f3ecfd,stroke:#8250df,color:#2d1259;
    class A,B,C,D,E step;
```

*Figure 2: Experimental workflow.*

<details>
<summary><b>Main TCP performance comparison</b></summary>

The primary experiment compares Reno, CUBIC and BBR under different RTT and buffer configurations. The experiment matrix contains 3 congestion control algorithms, 3 RTT configurations, 3 buffer multipliers and 3 repetitions per configuration. The total number of experiments is:

$$3 \times 3 \times 3 \times 3 = 81$$

The following metrics are collected:

- Sender throughput.
- Receiver throughput.
- TCP retransmissions.

Receiver throughput is used as the primary measure of delivered application goodput.

| Output                  | Path                             |
| ----------------------- | -------------------------------- |
| Raw results             | `results/tcp_matrix_results.csv` |
| Grouped average results | `results/average_results.csv`    |

</details>

<details>
<summary><b>Statistical analysis and result consistency</b></summary>

To evaluate the consistency of the main experiment results, statistical analysis is performed across the three repetitions of each configuration. The analysis calculates:

- Number of repetitions.
- Mean and standard deviation of receiver throughput.
- Mean and standard deviation of sender throughput.
- Mean and standard deviation of retransmissions.

The sample standard deviation is calculated as:

$$s = \sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}$$

where $s$ is the sample standard deviation, $x_i$ is an individual measurement, $\bar{x}$ is the sample mean and $n$ is the number of repetitions.

All 27 experiment configurations contain three repetitions. The results indicate whether performance measurements remain consistent across repeated runs.

Output: `results/average_results_with_std.csv`

</details>

<details>
<summary><b>Congestion window and RTT analysis</b></summary>

The congestion window and RTT are monitored using Linux socket statistics through the `ss` command. The behavior of Reno, CUBIC and BBR is measured under the following configuration:

| Parameter         | Configuration       |
| ----------------- | ------------------- |
| RTT               | 100 ms              |
| Buffer multiplier | 1x BDP              |
| Queue size        | 83 packets          |
| Sampling interval | Approximately 50 ms |
| Test duration     | 30 seconds          |

The updated time-series dataset contains 1,761 measurement samples. The collected metrics are:

- Congestion window (CWND).
- RTT.
- Slow-start threshold (SSTHRESH).
- Measurement timestamps.
- Congestion control algorithm.

Dataset: `results/cwnd_rtt_timeseries_50ms.csv`

Generated graphs: `plots/cwnd_vs_time.png`, `plots/rtt_vs_time.png`, `plots/ssthresh_vs_time.png`

</details>

<details>
<summary><b>Packet capture analysis</b></summary>

Packet captures are collected for Reno, CUBIC and BBR and inspected using Wireshark and TShark to investigate TCP-level behavior. The analysis focuses on:

- TCP retransmissions.
- Duplicate acknowledgements.
- TCP reset packets.
- TCP packet exchanges.
- Differences in packet-level behavior.

The captures provide supporting evidence for understanding TCP behavior at the packet level. They are diagnostic examples and do not represent all 81 experiments.

Capture directory: `captures/`

</details>

<details>
<summary><b>Same-algorithm competing flow and fairness analysis</b></summary>

This experiment investigates how two TCP flows using the same congestion control algorithm share a common bottleneck. The tested combinations are Reno / Reno, CUBIC / CUBIC and BBR / BBR.

| Parameter            | Value           |
| -------------------- | --------------- |
| Bottleneck bandwidth | 10 Mbps         |
| RTT                  | 100 ms          |
| Buffer multiplier    | 1x BDP          |
| Queue size           | 83 packets      |
| Test duration        | 30 seconds      |
| Repetitions          | 3 per algorithm |

Both flows transmit simultaneously through the shared bottleneck. The following metrics are collected:

- Flow 1 throughput.
- Flow 2 throughput.
- Total throughput.
- Flow 1 retransmissions.
- Flow 2 retransmissions.
- Jain's Fairness Index.

Jain's Fairness Index is calculated as:

$$J(x_1,x_2)=\frac{(x_1+x_2)^2}{2(x_1^2+x_2^2)}$$

where $x_1$ and $x_2$ represent the throughput of the two flows. For two positive flow throughputs, the index ranges from 0.5 to 1. A value closer to 1 indicates a more equal bandwidth distribution.

Results: `results/fairness_results.csv`, `results/fairness_summary.csv`

Generated graphs: `plots/fairness_comparison.png`, `plots/individual_flow_throughput.png`, `plots/total_throughput_fairness.png`

</details>

<details>
<summary><b>Extended mixed-algorithm fairness analysis</b></summary>

This experiment investigates how different TCP congestion control algorithms interact when competing for bandwidth. The tested pairs are Reno / CUBIC, Reno / BBR and CUBIC / BBR. Each pair is evaluated under two RTT conditions:

- **Equal RTT:** both flows use a base RTT of 100 ms.
- **Unequal RTT:** Flow 1 retains the base RTT of 100 ms. Flow 2 receives an additional 25 ms delay at each endpoint using Linux `netem`, introducing approximately 50 ms of additional round-trip delay.

| Parameter               | Value                                |
| ----------------------- | ------------------------------------ |
| Bottleneck bandwidth    | 10 Mbps                              |
| Base RTT                | 100 ms                               |
| Flow 1 additional delay | 0 ms                                 |
| Flow 2 additional delay | 25 ms per endpoint under unequal RTT |
| Buffer multiplier       | 1x BDP                               |
| Queue size              | 83 packets                           |
| Test duration           | 30 seconds                           |
| Planned repetitions     | 3 per pair and condition             |

The planned experiment matrix contains:

$$3 \times 2 \times 3 = 18$$

Two additional Reno / BBR measurements were also recorded, resulting in 20 total measurements. Consequently, Reno / BBR has four measurements per RTT condition, while the other pairs have three.

The following metrics are collected:

- Individual flow throughput.
- Total throughput.
- Individual flow retransmissions.
- Jain's Fairness Index.

Results: `results/fairness_extended_results.csv`, `results/fairness_extended_summary.csv`

Generated graphs: `plots/fairness_extended_jain.png`, `plots/fairness_extended_throughput.png`, `plots/fairness_extended_total.png`, `plots/fairness_extended_retransmissions.png`

</details>

<details>
<summary><b>Bufferbloat and queueing delay analysis</b></summary>

This experiment investigates how bottleneck buffer capacity affects network delay under TCP traffic. TCP Reno is used with a configured base RTT of 100 ms. Three buffer configurations (0.5x, 1x and 2x BDP) are each tested three times. The experiment follows two measurement stages:

1. **Baseline RTT measurement:** the average RTT is measured using Internet Control Message Protocol (ICMP) ping while the network is idle.
2. **Loaded RTT measurement:** TCP traffic is generated using `iperf3` while ping measurements are collected simultaneously.

The additional delay is calculated as:

$$\text{Additional Delay} = \text{Loaded RTT} - \text{Baseline RTT}$$

This provides an estimate of RTT inflation under network load.

> [!WARNING]
> Additional delay is estimated from the difference between loaded and idle ICMP RTT measurements. It is not a direct measurement of packet residence time inside the bottleneck queue.

Results: `results/bufferbloat_results.csv`

Generated graph: `plots/bufferbloat_delay.png`

</details>

<details>
<summary><b>TCP Tahoe vs TCP Reno simulation</b></summary>

A separate Python simulation demonstrates the differences between TCP Tahoe and TCP Reno. The simulation illustrates:

- Slow start.
- Congestion avoidance.
- Packet loss.
- Three duplicate acknowledgements (ACKs).
- Fast retransmit.
- Reno's simplified fast recovery behavior.
- Tahoe's return to slow start following packet loss.

This is an educational congestion control simulation rather than a packet-level implementation of the protocols.

Source: `simulator/tahoe_reno.py`

Generated graph: `plots/tahoe_vs_reno.png`

</details>

---

## Results and Analysis

All generated visualizations are stored in the `plots/` directory.

### Main TCP Performance Comparison

The main experiment matrix produced 81 measurements across 27 configurations. Receiver throughput generally ranged from approximately 8.2 Mbps to 9.3 Mbps across the tested configurations.

<details>
<summary><b>Figures: throughput and retransmissions</b></summary>

![Throughput comparison of Reno, CUBIC and BBR](plots/throughput_comparison.png)

*Figure 3: Throughput comparison of Reno, CUBIC and BBR.*

![Retransmissions comparison of Reno, CUBIC and BBR](plots/retransmissions_comparison.png)

*Figure 4: Retransmissions comparison of Reno, CUBIC and BBR.*

![Throughput versus buffer size at 20 ms RTT](plots/throughput_buffer_20ms.png)

*Figure 5: Throughput versus buffer size at 20 ms RTT.*

![Throughput versus buffer size at 50 ms RTT](plots/throughput_buffer_50ms.png)

*Figure 6: Throughput versus buffer size at 50 ms RTT.*

![Throughput versus buffer size at 100 ms RTT](plots/throughput_buffer_100ms.png)

*Figure 7: Throughput versus buffer size at 100 ms RTT.*

</details>

### Statistical Consistency

| Algorithm | Average Standard Deviation of Receiver Throughput (Mbps) |
| --------- | -------------------------------------------------------- |
| Reno      | 0.069                                                    |
| CUBIC     | 0.047                                                    |
| BBR       | 0.059                                                    |

### Congestion Window and RTT Behavior

The time-series dataset provides 1,761 samples collected from the three algorithms. The measurements allow investigation of changes in congestion window over time, RTT variation during transmission, differences in congestion window adaptation, changes in the slow-start threshold, and relationships between congestion window and network performance.

<details>
<summary><b>Figures: CWND, RTT and SSTHRESH</b></summary>

![Congestion window over time for Reno, CUBIC and BBR](plots/cwnd_vs_time.png)

*Figure 8: Congestion window over time.*

![RTT over time for Reno, CUBIC and BBR](plots/rtt_vs_time.png)

*Figure 9: RTT over time.*

![Slow-start threshold over time for Reno, CUBIC and BBR](plots/ssthresh_vs_time.png)

*Figure 10: Slow-start threshold over time.*

</details>

### Same-Algorithm Fairness Results

| Algorithm | Average Jain's Fairness Index |
| --------- | ----------------------------- |
| Reno      | 0.9733                        |
| CUBIC     | 0.9383                        |
| BBR       | 0.9944                        |

<details>
<summary><b>Figures: same-algorithm fairness</b></summary>

![Jain's Fairness Index for same-algorithm flows](plots/fairness_comparison.png)

*Figure 11: Jain's Fairness Index for same-algorithm competing flows.*

![Individual flow throughput for same-algorithm flows](plots/individual_flow_throughput.png)

*Figure 12: Individual flow throughput for same-algorithm competing flows.*

![Total throughput for same-algorithm flows](plots/total_throughput_fairness.png)

*Figure 13: Total throughput for same-algorithm competing flows.*

</details>

### Mixed-Algorithm Fairness Results

| Algorithm Pair | RTT Condition | Measurements | Average Jain's Fairness Index |
| -------------- | ------------- | ------------ | ----------------------------- |
| CUBIC / BBR    | Equal         | 3            | 0.9954                        |
| CUBIC / BBR    | Unequal       | 3            | 0.9286                        |
| Reno / BBR     | Equal         | 4            | 0.9528                        |
| Reno / BBR     | Unequal       | 4            | 0.9968                        |
| Reno / CUBIC   | Equal         | 3            | 0.9497                        |
| Reno / CUBIC   | Unequal       | 3            | 0.9720                        |

### Mixed-Algorithm Throughput Results

| Algorithm Pair | Equal RTT: Average Total Throughput (Mbps) | Unequal RTT: Average Total Throughput (Mbps) |
| -------------- | ------------------------------------------ | -------------------------------------------- |
| CUBIC / BBR    | 7.4950                                     | 7.0187                                       |
| Reno / BBR     | 7.1290                                     | 7.6125                                       |
| Reno / CUBIC   | 7.7300                                     | 7.4177                                       |

### Mixed-Algorithm Retransmission Results

| Algorithm Pair | Equal RTT: Average Total Retransmissions per Experiment | Unequal RTT: Average Total Retransmissions per Experiment |
| -------------- | ------------------------------------------------------- | --------------------------------------------------------- |
| CUBIC / BBR    | 238.67                                                  | 489.67                                                    |
| Reno / BBR     | 245.00                                                  | 405.25                                                    |
| Reno / CUBIC   | 242.00                                                  | 304.00                                                    |

<details>
<summary><b>Figures: mixed-algorithm fairness, throughput and retransmissions</b></summary>

![Jain's Fairness Index for mixed-algorithm flows](plots/fairness_extended_jain.png)

*Figure 14: Jain's Fairness Index for mixed-algorithm flows.*

![Individual flow throughput for mixed-algorithm flows](plots/fairness_extended_throughput.png)

*Figure 15: Individual flow throughput for mixed-algorithm flows.*

![Total throughput for mixed-algorithm flows](plots/fairness_extended_total.png)

*Figure 16: Total throughput for mixed-algorithm flows.*

![Retransmissions for mixed-algorithm flows](plots/fairness_extended_retransmissions.png)

*Figure 17: Retransmissions for mixed-algorithm flows.*

</details>

### Bufferbloat Results

| Buffer Size | Queue Size (packets) | Average Baseline RTT (ms) | Average Loaded RTT (ms) | Additional Delay (ms) |
| ----------- | -------------------- | ------------------------- | ----------------------- | --------------------- |
| 0.5x BDP    | 42                   | 102.30                    | 115.85                  | 13.55                 |
| 1x BDP      | 83                   | 105.87                    | 178.92                  | 73.06                 |
| 2x BDP      | 167                  | 102.99                    | 339.47                  | 236.48                |

These results are specific to TCP Reno under the tested 100 ms RTT configuration.

<details>
<summary><b>Figure: bufferbloat delay</b></summary>

![Additional delay versus buffer size](plots/bufferbloat_delay.png)

*Figure 18: Additional delay as a function of bottleneck buffer size.*

</details>

### TCP Tahoe vs TCP Reno Simulation

<details>
<summary><b>Figure: Tahoe vs Reno</b></summary>

![Congestion window behavior of TCP Tahoe and TCP Reno](plots/tahoe_vs_reno.png)

*Figure 19: Congestion window behavior of TCP Tahoe and TCP Reno in the educational simulation.*

</details>

---

## Discussion and Observations

### Statistical Consistency

CUBIC exhibited the lowest average condition-level standard deviation in receiver throughput across the tested configurations. This indicates that its receiver throughput measurements were comparatively consistent across repetitions in this experiment.

### Same-Algorithm Fairness

Under the tested configuration, BBR achieved the highest average fairness, while CUBIC showed greater imbalance between the two flows. These findings are limited to three repetitions under one RTT and buffer configuration.

### Mixed-Algorithm Fairness

- CUBIC / BBR experienced a decrease in average fairness under unequal RTT.
- Reno / BBR showed higher average fairness under unequal RTT.
- Reno / CUBIC also showed improved average fairness under unequal RTT.
- The impact of unequal RTT differed between algorithm pairs.

### Mixed-Algorithm Throughput

- Reno / CUBIC achieved the highest average total throughput under equal RTT.
- Reno / BBR achieved the highest average total throughput under unequal RTT.
- CUBIC / BBR experienced a decrease in average total throughput under unequal RTT.

### Mixed-Algorithm Retransmissions

- CUBIC / BBR had the highest average retransmissions under unequal RTT.
- Reno / CUBIC had the lowest average retransmissions under unequal RTT.
- All three algorithm pairs experienced an increase in average retransmissions under unequal RTT.

### Bufferbloat

The bufferbloat experiment demonstrated a clear relationship between buffer capacity and additional network delay. Average additional delay increased from 13.55 ms at 0.5x BDP to 236.48 ms at 2x BDP. Increasing buffer capacity therefore does not necessarily improve application performance, as larger queues can introduce substantial latency under sustained traffic.

> [!NOTE]
> All observations are specific to the tested topology, traffic configuration and experimental conditions.

### Conclusion

This project provides a measurement-based comparison of TCP Reno, CUBIC and BBR using a controlled Mininet network environment. The main experiment matrix evaluates throughput and retransmissions under varying RTT and buffer configurations. Statistical analysis examines the consistency of repeated measurements, while CWND and RTT monitoring provides insight into the behavior of the algorithms over time. Packet capture analysis provides additional visibility into TCP-level communication.

The fairness experiments investigate bandwidth distribution between flows using identical and mixed congestion control algorithms. Equal and unequal RTT conditions demonstrate how different algorithm combinations interact when competing for a shared bottleneck. The bufferbloat experiment further demonstrates how bottleneck buffer capacity can influence network latency under sustained traffic. Finally, the Tahoe vs Reno simulation illustrates the differences in their congestion control responses to packet loss.

Together, these experiments provide practical insight into TCP congestion control, throughput, latency, retransmissions and bandwidth fairness through network emulation and experimental analysis.

---

## Repository Structure

<details>
<summary><b>Show directory tree</b></summary>

```text
cn-tcp-lab/
├── topology/
│   ├── dumbbell.py                            Dumbbell topology definition
│   └── __init__.py                            Package initializer
├── measurement/
│   ├── run_experiment.py                      Main TCP experiment matrix
│   ├── collect_cwnd_rtt.py                    CWND and RTT time-series collection
│   ├── competing_flows.py                     Same-algorithm and mixed-algorithm fairness experiments
│   ├── collect_bufferbloat.py                 Bufferbloat experiments
│   └── __init__.py                            Package initializer
├── simulator/
│   └── tahoe_reno.py                          Tahoe vs Reno educational simulation
├── analysis/
│   ├── analyze_results.py                     Statistical analysis of the main experiments
│   ├── analyze_results_before_std.py          Earlier analysis script, before standard deviation was added
│   ├── plot_results.py                        Main performance graphs
│   ├── plot_cwnd_rtt.py                       CWND, RTT and SSTHRESH graphs
│   ├── plot_fairness.py                       Same-algorithm fairness graphs
│   ├── plot_fairness_extended.py              Mixed-algorithm fairness graphs
│   └── plot_bufferbloat.py                    Bufferbloat graph
├── results/
│   ├── tcp_matrix_results.csv                 Raw results of the main experiment matrix
│   ├── average_results.csv                    Grouped average results
│   ├── average_results_with_std.csv           Averages with standard deviations
│   ├── tcp_results.csv                        TCP experiment results
│   ├── cwnd_rtt_timeseries_50ms.csv           CWND and RTT time-series dataset
│   ├── fairness_results.csv                   Raw same-algorithm fairness results
│   ├── fairness_summary.csv                   Same-algorithm fairness summary
│   ├── fairness_extended_results.csv          Raw mixed-algorithm fairness results
│   ├── fairness_extended_summary.csv          Mixed-algorithm fairness summary
│   └── bufferbloat_results.csv                Bufferbloat results
├── plots/
│   ├── throughput_comparison.png              Throughput comparison
│   ├── retransmissions_comparison.png         Retransmissions comparison
│   ├── throughput_buffer_20ms.png             Throughput versus buffer size, 20 ms RTT
│   ├── throughput_buffer_50ms.png             Throughput versus buffer size, 50 ms RTT
│   ├── throughput_buffer_100ms.png            Throughput versus buffer size, 100 ms RTT
│   ├── cwnd_vs_time.png                       CWND over time
│   ├── rtt_vs_time.png                        RTT over time
│   ├── ssthresh_vs_time.png                   SSTHRESH over time
│   ├── fairness_comparison.png                Same-algorithm fairness
│   ├── individual_flow_throughput.png         Same-algorithm individual flow throughput
│   ├── total_throughput_fairness.png          Same-algorithm total throughput
│   ├── fairness_extended_jain.png             Mixed-algorithm Jain's Fairness Index
│   ├── fairness_extended_throughput.png       Mixed-algorithm individual flow throughput
│   ├── fairness_extended_total.png            Mixed-algorithm total throughput
│   ├── fairness_extended_retransmissions.png  Mixed-algorithm retransmissions
│   ├── bufferbloat_delay.png                  Additional delay versus buffer size
│   └── tahoe_vs_reno.png                      Tahoe vs Reno simulation
├── captures/
│   ├── reno_test.pcap                         Diagnostic capture, Reno
│   ├── cubic_test.pcap                        Diagnostic capture, CUBIC
│   ├── bbr_test.pcap                          Diagnostic capture, BBR
│   ├── demo.pcapng                            Demonstration capture
│   ├── iperf-test.pcapng                      Diagnostic capture, iperf3 test
│   └── tcpdump-test.pcapng                    Diagnostic capture, tcpdump test
└── README.md                                  Project documentation
```

</details>

> [!NOTE]
> The `.venv/`, `.git/`, Python cache files and temporary backups are not required in the final submission.

---

## Limitations and Notes

> [!WARNING]
> Results are specific to the tested emulated environment and configurations.

- The experiments are conducted in a virtualized Mininet environment rather than a physical network.
- The main TCP experiment matrix contains 81 measurements.
- Statistical analysis is based on three repetitions per main experiment configuration.
- CWND and RTT time-series measurements use a separate configuration of 100 ms RTT and 1x BDP.
- Packet captures are diagnostic examples rather than captures from every experiment.
- Same-algorithm fairness results are based on one RTT and buffer configuration.
- Extended mixed-algorithm fairness results contain 20 measurements, including two additional Reno / BBR measurements.
- Unequal RTT experiments apply an additional 25 ms delay at each endpoint of Flow 2.
- Bufferbloat measurements use TCP Reno at 100 ms RTT and compare idle and loaded ICMP RTT.
- Additional bufferbloat delay represents RTT inflation, not direct packet queue residence time.
- Tahoe vs Reno is a simplified educational simulation.
- Results may vary between runs due to system scheduling, virtualization and network emulation overhead.
- Existing CSV datasets should be preserved when performing new experiments.

---

## References

[TO BE FILLED]

## License and Acknowledgements

[TO BE FILLED]
