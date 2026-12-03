# UDP Ping Tool

A lightweight network diagnostic tool built using Python
and UDP sockets. It measures round-trip latency and packet
loss through client-server communication.

## Features

- UDP client-server communication
- Round-trip time (RTT) measurement
- Packet loss detection
- Timeout handling
- Detection of delayed responses
- Minimum, average, maximum, and standard deviation of RTT
- Continuous ping monitoring
- Simulated network delay and packet loss

## Requirements

- Python 3
- No external dependencies

## Usage

Start the server:

```bash
python3 SimplePingServer.py
```

In a separate terminal, run the client:

```bash
python3 SimplePingClient.py
```

The client sends 30 UDP packets and displays network
performance statistics.

### Continuous Ping Mode

```bash
python3 SimplePingClient_Extension1.py
```

Press Ctrl+C to stop monitoring and display the
final statistics.

## Configuration

- Default host: 127.0.0.1
- Default port: 12345
- Timeout: 55 milliseconds
- Continuous ping interval: 1 second

## Academic Context

Developed for CS331: Computer Networks at Colby College,
Fall 2026.

The original server implementation was provided by
Professor Ying Li.
