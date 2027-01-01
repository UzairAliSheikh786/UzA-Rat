#!/usr/bin/env python3

"""
UzA Rat - Educational Agent Simulator

This program demonstrates the client side of a TCP
client/server architecture.

Only predefined educational commands are supported.
No arbitrary shell or PowerShell commands are executed.
"""

import socket
import platform
from datetime import datetime

from crypto.crypto_handler import (
    encrypt_message,
    decrypt_message
)


# ============================================================
# Configuration
# ============================================================

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 9001

BUFFER_SIZE = 4096
MAX_PACKET_SIZE = 16 * 1024  # Maximum encrypted packet size (bytes)

ENCRYPTION_KEY = b"UzA-Rat-Lab-Key!"


# ============================================================
# Network Functions
# ============================================================

def send_packet(sock, message):
    """
    Encrypt a message and send it to the server.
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
# Command Handler
# ============================================================

def handle_command(command):
    """
    Process only predefined educational commands.
    """

    command = command.strip().upper()

    if command == "PING":

        return "PONG"

    elif command == "INFO":

        return (
            f"UzA-Rat Educational Agent | "
            f"OS={platform.system()} | "
            f"Release={platform.release()} | "
            f"Architecture={platform.machine()}"
        )

    elif command == "TIME":

        return datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    elif command == "HELP":

        return (
            "Allowed commands: "
            "PING, INFO, TIME, HELP, EXIT"
        )

    elif command == "EXIT":

        return "Agent shutting down."

    return "Command rejected."


# ============================================================
# Agent
# ============================================================

def start_agent():

    print("=" * 60)
    print("UzA Rat - Educational Agent Simulator")
    print("=" * 60)

    print(
        f"[*] Connecting to "
        f"{SERVER_HOST}:{SERVER_PORT}"
    )

    client_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:

        client_socket.connect(
            (SERVER_HOST, SERVER_PORT)
        )

        print(
            "[+] Connected to educational C2 server."
        )

        while True:

            command = receive_packet(
                client_socket
            )

            if command is None:

                print(
                    "[-] Server disconnected."
                )

                break

            print(
                f"[SERVER] {command}"
            )

            response = handle_command(
                command
            )

            send_packet(
                client_socket,
                response
            )

            if command == "EXIT":
                break

    except ConnectionRefusedError:

        print(
            "[-] Connection refused."
        )

        print(
            "[!] Make sure the server is running."
        )

    except KeyboardInterrupt:

        print(
            "\n[*] Agent stopped."
        )

    except Exception as error:

        print(
            f"[!] Agent error: {error}"
        )

    finally:

        client_socket.close()

        print(
            "[*] Agent connection closed."
        )


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":
    start_agent()
