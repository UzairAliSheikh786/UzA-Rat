# UzA-Rat - Educational C2 Simulator

A modular, multi-threaded Command and Control (C2) simulation environment written in Python. Designed for offensive security research, red team adversary emulation, and network traffic security analysis in lab environments.

## Features
- **Client-Server Architecture:** Multi-threaded C2 server and agent built using Python sockets (`socket`, `threading`).
- **Application-Layer Encryption:** Demonstrates reversible XOR payload encryption before TCP transmission.
- **Strict Command Boundaries:** Restricts execution to safe demonstration commands (`PING`, `INFO`, `TIME`, `HELP`, `EXIT`).
- **Network Traffic Inspection:** Allows packet inspection of application-layer payloads via tools like Wireshark.

## Project Structure
```text
UzA-Rat/
├── agent/
│   └── agent.py          # Educational agent simulator
├── crypto/
│   └── crypto_handler.py  # XOR encryption module
├── server/
│   └── c2_server.py       # Educational C2 server simulator
└── scripts/
    └── setup_lab.sh       # Lab environment setup script
How to Run the Project
1. Set Up Lab Environment
Make the lab setup script executable and run it:

Bash
chmod +x scripts/setup_lab.sh
./scripts/setup_lab.sh
2. Start the C2 Listener Server
In your first Kali terminal (Server side), navigate to the root directory and start the C2 server module:

Bash
cd ~/UzA-Rat
python3 -m server.c2_server
3. Start the Agent Client
In a second Kali terminal (Agent side), connect the agent to the C2 listener:

Bash
cd ~/UzA-Rat
python3 -m agent.agent
4. Interactive Commands
Once connected, enter any of the following commands in the C2 Server terminal (C2>):

PING - Tests agent connectivity (returns PONG).

INFO - Retrieves agent operating system and system architecture metadata.

TIME - Fetches the current timestamp from the target agent.

HELP - Displays allowed laboratory commands.

EXIT - Safely closes the session.

Disclaimer
This project is strictly for educational, academic research, and safe laboratory demonstration purposes. It runs on 127.0.0.1 and does not execute arbitrary shell commands.
