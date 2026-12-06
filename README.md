# Comparative Analysis of TCP Congestion Control Algorithms: Reno, CUBIC and BBR

This project presents an experimental performance comparison of three widely used Transmission Control Protocol (TCP) congestion control algorithms: TCP Reno, TCP CUBIC and TCP Bottleneck Bandwidth and Round-trip propagation time (BBR). The algorithms are evaluated in a Mininet-emulated dumbbell topology in terms of throughput, retransmissions, congestion window (CWND), round-trip time (RTT), bufferbloat and bandwidth fairness. The study is extended with competing-flow experiments, an analysis of unequal RTTs and bottleneck buffer capacity, and an educational simulation of TCP Tahoe and TCP Reno.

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

## Objectives

The primary objectives are as follows:

1. Compare TCP Reno, CUBIC and BBR under different network conditions.
2. Evaluate throughput under varying RTT and buffer configurations.
3. Analyze TCP retransmissions and congestion window behavior.
4. Investigate how buffer capacity affects network delay and bufferbloat.
5. Examine bandwidth fairness when multiple TCP flows share a bottleneck.
6. Study interactions between different congestion control algorithms.
7. Investigate the impact of unequal RTTs on competing TCP flows.
8. Analyze experimental consistency using statistical measures.
9. Demonstrate the differences between TCP Tahoe and TCP Reno.

## Network Topology and Architecture

The project uses a routed dumbbell topology consisting of:

- Four end hosts: `h1`, `h2`, `h3` and `h4`.
- Two routers: `r1` and `r2`.
- Two access switches: `s1` and `s2`.
- A shared central bottleneck link connecting the routers.

The two communication paths share the same bottleneck link, which allows multiple TCP flows to compete for limited bandwidth.

```text
h1 (10.0.1.10) ---+                                         +--- h3 (10.0.3.10)
                  |                                         |
                  s1 --- r1 ====== bottleneck link ====== r2 --- s2
                  |      10.0.1.1                10.0.3.1   |
h2 (10.0.1.11) ---+      10.0.2.1 ---- 10.0.2.2             +--- h4 (10.0.3.11)
```

*Figure 1: Routed dumbbell topology. The link between `r1` and `r2` is the shared bottleneck.*

## Tools and Technologies

| Tool            | Version          | Purpose                                              |
| --------------- | ---------------- | ---------------------------------------------------- |
| Ubuntu          | 24.04            | Operating system                                     |
| VirtualBox      | [TO BE FILLED]   | Virtual machine environment                          |
| Python 3        | [TO BE FILLED]   | Experiment automation and analysis                   |
| Mininet         | [TO BE FILLED]   | Network emulation                                    |
| Open vSwitch    | [TO BE FILLED]   | Virtual network switching                            |
| Linux TCP stack | [TO BE FILLED]   | Real TCP congestion control                          |
| `iperf3`        | [TO BE FILLED]   | TCP traffic generation and throughput measurement    |
| `ss`            | [TO BE FILLED]   | Congestion window and RTT monitoring                 |
| `tc` / `netem`  | [TO BE FILLED]   | Network configuration and delay emulation            |
| `tcpdump`       | [TO BE FILLED]   | Packet capture                                       |
| Wireshark       | [TO BE FILLED]   | Packet inspection and visualization                  |
| TShark          | [TO BE FILLED]   | Command-line packet analysis                         |
| Pandas          | [TO BE FILLED]   | Data processing and statistical analysis             |
| Matplotlib      | [TO BE FILLED]   | Graph generation                                     |

## Prerequisites and Installation

### System Requirements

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

### Installation Steps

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

> Note: Mininet uses the system Python installation. Mininet experiment scripts are therefore executed using `sudo python3`, while Python analysis scripts are executed inside the activated virtual environment.

## Usage

Run the following commands from the repository root.

### Main TCP Experiments

```bash
sudo python3 -m measurement.run_experiment
```

### Statistical Analysis

```bash
python3 analysis/analyze_results.py
```

### Main Performance Graphs

```bash
python3 analysis/plot_results.py
```

### CWND and RTT Measurements

```bash
sudo python3 -m measurement.collect_cwnd_rtt
```

Generate the corresponding graphs:

```bash
python3 analysis/plot_cwnd_rtt.py
```

### Same-Algorithm Fairness Analysis

```bash
sudo python3 -m measurement.competing_flows
```

Generate the fairness graphs:

```bash
python3 analysis/plot_fairness.py
```

### Extended Mixed-Algorithm Fairness Analysis

The extended mixed-algorithm experiment uses the competing-flow measurement implementation with its extended configuration. Generate the corresponding graphs:

```bash
python3 analysis/plot_fairness_extended.py
```

### Bufferbloat Experiments

```bash
sudo python3 -m measurement.collect_bufferbloat
```

Generate the bufferbloat graph:

```bash
python3 analysis/plot_bufferbloat.py
```

### Tahoe vs Reno Simulation

```bash
python3 simulator/tahoe_reno.py
```

## Configuration

### Topology Parameters

| Parameter                | Configuration        |
| ------------------------ | -------------------- |
| Bottleneck bandwidth     | 10 Mbps              |
| Access link bandwidth    | 100 Mbps             |
| RTT configurations       | 20 ms, 50 ms, 100 ms |
| Buffer multipliers       | 0.5x, 1x, 2x BDP     |
| Packet size              | 1500 bytes           |
| Number of end hosts      | 4                    |
| Number of routers        | 2                    |
| Number of switches       | 2                    |

### IP Addressing

| Device                  | IP Address  |
| ----------------------- | ----------- |
| `h1`                    | `10.0.1.10` |
| `h2`                    | `10.0.1.11` |
| `r1` (left interface)   | `10.0.1.1`  |
| `r1` (bottleneck interface) | `10.0.2.1` |
| `r2` (bottleneck interface) | `10.0.2.2` |
| `r2` (right interface)  | `10.0.3.1`  |
| `h3`                    | `10.0.3.10` |
| `h4`                    | `10.0.3.11` |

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

## Experimental Methodology

### Main TCP Performance Comparison

The primary experiment compares Reno, CUBIC and BBR under different RTT and buffer configurations. The experiment matrix contains:

- 3 congestion control algorithms.
- 3 RTT configurations.
- 3 buffer multipliers.
- 3 repetitions per configuration.

The total number of experiments is:

$$3 \times 3 \times 3 \times 3 = 81$$

The following metrics are collected:

- Sender throughput.
- Receiver throughput.
- TCP retransmissions.

Receiver throughput is used as the primary measure of delivered application goodput.

| Output                              | Path                             |
| ----------------------------------- | -------------------------------- |
| Raw results                         | `results/tcp_matrix_results.csv` |
| Grouped average results             | `results/average_results.csv`    |

### Statistical Analysis and Result Consistency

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

### Congestion Window and RTT Analysis

The congestion window and RTT are monitored using Linux socket statistics through the `ss` command. The behavior of Reno, CUBIC and BBR is measured under the following configuration:

| Parameter           | Configuration           |
| ------------------- | ----------------------- |
| RTT                 | 100 ms                  |
| Buffer multiplier   | 1x BDP                  |
| Queue size          | 83 packets              |
| Sampling interval   | Approximately 50 ms     |
| Test duration       | 30 seconds              |

The updated time-series dataset contains 1,761 measurement samples. The collected metrics are:

- Congestion window (CWND).
- RTT.
- Slow-start threshold (SSTHRESH).
- Measurement timestamps.
- Congestion control algorithm.

These measurements allow the comparison of congestion window adaptation and RTT behavior over time.

Dataset: `results/cwnd_rtt_timeseries_50ms.csv`

Generated graphs: `plots/cwnd_vs_time.png`, `plots/rtt_vs_time.png`, `plots/ssthresh_vs_time.png`

### Packet Capture Analysis

Packet captures are collected for Reno, CUBIC and BBR and inspected using Wireshark and TShark to investigate TCP-level behavior. The analysis focuses on:

- TCP retransmissions.
- Duplicate acknowledgements.
- TCP reset packets.
- TCP packet exchanges.
- Differences in packet-level behavior.

The captures provide supporting evidence for understanding TCP behavior at the packet level. They are diagnostic examples and do not represent all 81 experiments.

Capture directory: `captures/`

### Same-Algorithm Competing Flow and Fairness Analysis

This experiment investigates how two TCP flows using the same congestion control algorithm share a common bottleneck. The following combinations are tested:

- Reno / Reno
- CUBIC / CUBIC
- BBR / BBR

| Parameter              | Value            |
| ---------------------- | ---------------- |
| Bottleneck bandwidth   | 10 Mbps          |
| RTT                    | 100 ms           |
| Buffer multiplier      | 1x BDP           |
| Queue size             | 83 packets       |
| Test duration          | 30 seconds       |
| Repetitions            | 3 per algorithm  |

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

### Extended Mixed-Algorithm Fairness Analysis

This experiment investigates how different TCP congestion control algorithms interact when competing for bandwidth. Three mixed algorithm pairs are tested:

- Reno / CUBIC
- Reno / BBR
- CUBIC / BBR

Each pair is evaluated under two RTT conditions:

- **Equal RTT:** both flows use a base RTT of 100 ms.
- **Unequal RTT:** Flow 1 retains the base RTT of 100 ms. Flow 2 receives an additional 25 ms delay at each endpoint using Linux `netem`, introducing approximately 50 ms of additional round-trip delay.

| Parameter                 | Value                                     |
| ------------------------- | ----------------------------------------- |
| Bottleneck bandwidth      | 10 Mbps                                   |
| Base RTT                  | 100 ms                                    |
| Flow 1 additional delay   | 0 ms                                      |
| Flow 2 additional delay   | 25 ms per endpoint under unequal RTT      |
| Buffer multiplier         | 1x BDP                                    |
| Queue size                | 83 packets                                |
| Test duration             | 30 seconds                                |
| Planned repetitions       | 3 per pair and condition                  |

The planned experiment matrix contains:

$$3 \times 2 \times 3 = 18$$

Two additional Reno / BBR measurements were also recorded, resulting in 20 total measurements. Consequently, Reno / BBR has four measurements per RTT condition, while the other pairs have three.

The following metrics are collected:

- Individual flow throughput.
- Total throughput.
- Individual flow retransmissions.
-
