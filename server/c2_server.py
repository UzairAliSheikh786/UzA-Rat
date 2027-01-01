#!/usr/bin/env python3

"""
UzA Rat - Educational C2 Server Simulator

Purpose:
    Demonstrates TCP client/server communication,
    multi-threading, packet framing, and encrypted
    application-layer messages.

Safety:
    - Uses the local loopback interface.
    - Accepts only predefined educational commands.
    - Does not execute arbitrary shell commands.
"""

import socket
import threading

from crypto.crypto_handler import (
    encrypt_message,
    decrypt_message
)


# ============================================================
# Configuration
# ============================================================

HOST = "127.0.0.1"
PORT = 9001

BUFFER_SIZE = 4096
MAX_PACKET_SIZE = 16 * 1024  # Maximum encrypted packet size (bytes)

# Same demonstration key used by the agent.
ENCRYPTION_KEY = b"UzA-Rat-Lab-Key!"


# ============================================================
# Packet Transmission
# ============================================================

def send_packet(sock, message):
    """
    Encrypt and send one application-layer message.

    A newline is appended so the receiver knows where
    the current laboratory packet ends.
    """

    encrypted = encrypt_message(
        message,
        ENCRYPTION_KEY
    )

    sock.sendall(
        encrypted + b"\n"
    )


def receive_packet(sock):
    """
    Receive one newline-delimited encrypted packet.
    Reject input that exceeds MAX_PACKET_SIZE.
    """

    data = bytearray()

    while True:
        chunk = sock.recv(BUFFER_SIZE)

        if not chunk:
            return None

        newline_index = chunk.find(b"\\n")
        if newline_index >= 0:
            data.extend(chunk[:newline_index])
            if len(data) > MAX_PACKET_SIZE:
                return None
            break

        data.extend(chunk)
        if len(data) > MAX_PACKET_SIZE:
            return None

    return decrypt_message(
        bytes(data),
        ENCRYPTION_KEY
    )

# ============================================================
# Agent Connection Handler
# ============================================================

def handle_client(client_socket, client_address):
    """
    Handle one connected educational agent.

    Each connection gets its own thread, allowing the
    server to demonstrate multiple simultaneous clients.
    """

    print()
    print(
        f"[+] Agent connected: "
        f"{client_address[0]}:{client_address[1]}"
    )

    try:

        # Request basic simulated information.
        send_packet(
            client_socket,
            "INFO"
        )

        response = receive_packet(
            client_socket
        )

        if response:
            print(
                f"[AGENT INFO] {response}"
            )

        # ----------------------------------------------------
        # Interactive educational command loop
        # ----------------------------------------------------

        allowed_commands = {
            "PING",
            "INFO",
            "TIME",
            "HELP",
            "EXIT"
        }

        while True:

            print()
            print("Available commands:")
            print("  PING")
            print("  INFO")
            print("  TIME")
            print("  HELP")
            print("  EXIT")

            command = input(
                "\nC2> "
            ).strip().upper()

            if not command:
                continue

            # Security boundary:
            # only predefined commands are accepted.
            if command not in allowed_commands:

                print(
                    "[-] Command not allowed."
                )

                continue

            send_packet(
                client_socket,
                command
            )

            response = receive_packet(
                client_socket
            )

            if response is None:

                print(
                    "[-] Agent disconnected."
                )

                break

            print(
                f"[RESPONSE] {response}"
            )

            if command == "EXIT":
                break

    except ConnectionResetError:

        print(
            "[-] Agent connection was reset."
        )

    except BrokenPipeError:

        print(
            "[-] Agent connection was closed."
        )

    except Exception as error:

        print(
            f"[!] Client handler error: {error}"
        )

    finally:

        client_socket.close()

        print(
            f"[-] Connection closed: "
            f"{client_address[0]}:{client_address[1]}"
        )


# ============================================================
# Start Server
# ============================================================

def start_server():
    """
    Create the TCP server and wait for connections.
    """

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    # Allows the server to restart quickly after shutdown.
    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server_socket.bind(
        (HOST, PORT)
    )

    server_socket.listen(5)

    print("=" * 60)
    print("UzA Rat - Educational C2 Server Simulator")
    print("=" * 60)

    print(
        f"[*] Listening on {HOST}:{PORT}"
    )

    print(
        "[*] Waiting for educational agent..."
    )

    try:

        while True:

            client_socket, client_address = (
                server_socket.accept()
            )

            # Create a separate thread for each client.
            client_thread = threading.Thread(
                target=handle_client,
                args=(
                    client_socket,
                    client_address
                ),
                daemon=True
            )

            client_thread.start()

    except KeyboardInterrupt:

        print(
            "\n[*] Server shutting down..."
        )

    finally:

        server_socket.close()


# ============================================================
# Program Entry Point
# ============================================================

if __name__ == "__main__":
    start_server()
