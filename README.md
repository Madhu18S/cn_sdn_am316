# SDN-Based Port Status Monitoring Tool using POX & Mininet

##  Problem Statement

The objective of this project is to design and implement a Software Defined Networking (SDN) based tool to monitor switch port status in real-time. The system detects port up/down events, logs changes, and provides alerts for network state changes.

---

##  Concept

This project leverages SDN principles by separating the control plane from the data plane. A centralized controller (POX) dynamically monitors and manages network behavior, while the OpenFlow switch (Mininet) handles packet forwarding.

---

##  Architecture

Controller (POX) ↔ OpenFlow Switch ↔ Hosts (Mininet)

* Controller: Implements monitoring logic
* Switch: Executes flow rules
* Hosts: Generate network traffic

---

##  Technologies Used

* POX Controller (Python-based SDN controller)
* Mininet (Network emulator)
* OpenFlow Protocol
* Ubuntu (WSL Environment)

---

##  Setup Instructions

### 1. Start the Controller

```bash
cd ~/pox
./pox.py port_monitor
```

### 2. Start Mininet

```bash
sudo mn --controller=remote --topo single,3
```

---

##  Test Scenarios

###  Normal Operation

```bash
pingall
```

All hosts successfully communicate (0% packet loss).

---

###  Failure Simulation (Port Down)

```bash
link s1 h1 down
```

* Communication fails
* Alert is generated
* Event is logged

---

###  Recovery

```bash
link s1 h1 up
```

* Network connectivity is restored
* Flow rules re-established

---

##  Performance Analysis

### Latency Measurement

```bash
h1 ping h2
```

### Throughput Measurement

```bash
iperf h1 h2
```

---

##  Flow Table Inspection

```bash
sh ovs-ofctl dump-flows s1
```

Demonstrates dynamic installation of flow rules by the controller.

---

##  Features

* Real-time port status monitoring
* Event detection (port up/down)
* Alert system for network changes
* Logging mechanism for tracking events
* Dynamic flow rule installation (learning switch)

---

##  Project Structure

```
SDN-Port-Monitor/
│
├── port_monitor.py
├── port_log.txt
├── screenshots/
└── README.md
```

---

##  Proof of Execution

Screenshots include:

* Controller startup
* Successful ping results
* Port failure and recovery
* Throughput results
* Flow table entries
* Log file output

---

##  Key Learnings

* Understanding SDN architecture
* Implementing OpenFlow-based controllers
* Handling real-time network events
* Designing monitoring systems

---

##  References

* Mininet Documentation
* POX Controller Documentation
* OpenFlow Specification
