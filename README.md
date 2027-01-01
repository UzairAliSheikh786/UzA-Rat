# UzA-Rat — Educational C2 Simulator

A small Python client/server lab for learning how command-and-control (C2) communication patterns work and how network traffic can be inspected in a controlled environment.

> **Scope:** This is an educational simulator, not a production remote-access tool. Run it only on systems and networks you own or are explicitly authorized to use.

## Learning objectives

- Understand a basic client/server communication flow using Python sockets.
- Observe application-layer messages in a controlled lab with tools such as Wireshark.
- Practise separating client, server, and helper modules.
- Explore why custom XOR obfuscation is not secure encryption.

## Demonstration commands

The simulator is intended to expose only a small, fixed set of demonstration commands:

- `PING` — test connectivity.
- `INFO` — display limited client environment information.
- `TIME` — return a timestamp.
- `HELP` — list supported demo commands.
- `EXIT` — close the session.

It is not intended to provide arbitrary shell execution, persistence, stealth, credential collection, or deployment to third-party systems.

## Project structure

```text
UzA-Rat/
├── agent/
│   └── agent.py
├── crypto/
│   └── crypto_handler.py
├── server/
│   └── c2_server.py
└── scripts/
    └── setup_lab.sh
```

## Run the lab

Use an isolated local lab or private virtual network. Review the source code before running it.

```bash
chmod +x scripts/setup_lab.sh
./scripts/setup_lab.sh
```

Start the server in one terminal:

```bash
python3 -m server.c2_server
```

Start the demo client in a second terminal:

```bash
python3 -m agent.agent
```

Use only the fixed demonstration commands listed above, then exit the session.

## Security notes and limitations

- XOR is reversible obfuscation, **not cryptographically secure encryption**. Do not use it to protect real data.
- Keep testing confined to localhost or an isolated lab you control.
- Do not expose the listener to public networks.
- Do not use real credentials, personal data, or production systems in demonstrations.
- This project has not been represented as independently security-audited or production-ready.

## Author

[Uzair Ali](https://github.com/UzairAliSheikh786)

## Search Keywords

python, python-sockets, client-server, network-programming, command-and-control-simulator, c2-simulator, cybersecurity-lab, educational-security-tool, network-traffic-analysis, wireshark, protocol-analysis, socket-programming, tcp-communication, client-server-architecture, controlled-lab, security-research, defensive-security, malware-analysis-learning, network-security, python-project, modular-python, xor-obfuscation, secure-coding-awareness, lab-environment, authorized-testing, cybersecurity-education, communication-protocols, debugging, software-engineering, ethical-hacking-lab
