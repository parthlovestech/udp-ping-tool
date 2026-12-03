
# CS331 Project 4 - Extension 1
# Continuous UDP Ping (until Ctrl+C)

import socket
import time
import statistics

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 12345
TIMEOUT = 0.055  # 55 milliseconds


def main():
    # Create UDP socket
    client_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    rtt_values = []
    packets_sent = 0
    packets_received = 0

    print(f"PING {SERVER_HOST}:{SERVER_PORT}")
    print("Press Ctrl+C to stop and view statistics.\n")

    try:
        # Continuously send packets until interrupted
        while True:
            seq = packets_sent + 1

            # Create unique packet content
            message = f"Ping {seq} {time.time()}"
            message_bytes = message.encode("utf-8")

            start_time = time.perf_counter()

            # Send packet to server
            client_socket.sendto(
                message_bytes,
                (SERVER_HOST, SERVER_PORT)
            )
            packets_sent += 1

            deadline = start_time + TIMEOUT
            received_reply = False

            while True:
                remaining_time = deadline - time.perf_counter()

                if remaining_time <= 0:
                    break

                client_socket.settimeout(remaining_time)

                try:
                    response, address = client_socket.recvfrom(8000)
                    end_time = time.perf_counter()

                    # Ignore delayed responses from earlier pings
                    if response != message_bytes:
                        continue

                    rtt = (end_time - start_time) * 1000

                    rtt_values.append(rtt)
                    packets_received += 1
                    received_reply = True

                    print(
                        f"from {address[0]} "
                        f"seq={seq} "
                        f"rtt={rtt:.3f} ms"
                    )

                    break

                except socket.timeout:
                    break

            if not received_reply:
                print(f"Request {seq} timed out")

            # Pause between pings to resemble standard ping
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n^C")

    finally:
        client_socket.close()

        # Compute statistics on shutdown
        if packets_sent > 0:
            packet_loss = (
                (packets_sent - packets_received)
                / packets_sent
            ) * 100
        else:
            packet_loss = 0.0

        print(f"\n--- {SERVER_HOST} ping statistics ---")
        print(
            f"{packets_sent} packets transmitted, "
            f"{packets_received} packets received, "
            f"{packet_loss:.2f}% packet loss"
        )

        if rtt_values:
            min_rtt = min(rtt_values)
            avg_rtt = statistics.mean(rtt_values)
            max_rtt = max(rtt_values)
            stddev_rtt = statistics.pstdev(rtt_values)

            print(
                "round-trip min/avg/max/stddev = "
                f"{min_rtt:.3f}/{avg_rtt:.3f}/"
                f"{max_rtt:.3f}/{stddev_rtt:.3f} ms"
            )
        else:
            print("No responses received.")
            print("RTT statistics are unavailable.")


if __name__ == "__main__":
    main()
