\# Network Packet Analyzer



\## Overview



Network Packet Analyzer is a simple Python project that captures and analyzes live network packets using the PyShark library.



The project listens to network traffic from a selected network interface, such as Wi-Fi, and displays useful information about each captured packet in a clear and readable format.



This project is useful for learning the basics of network monitoring, packet capturing, and understanding how data moves across a network.



\---



\## Project Idea



The main goal of this project is to build a basic packet analyzer that can capture network packets and show important details about them, such as:



\- Packet number

\- Protocol used

\- Packet length

\- Source IP address

\- Destination IP address

\- Source port

\- Destination port





\---



\## Features



\- Captures live network packets

\- Displays packet information in the terminal

\- Shows the highest protocol layer used in each packet

\- Shows packet size in bytes

\- Extracts source and destination IP addresses when available

\- Extracts source and destination ports for TCP/UDP packets when available

\- Handles packets safely without stopping the program when some fields are missing



\---



\## Technologies Used



\- Python

\- PyShark

\- Wireshark

\- TShark



\---



\## Requirements



Before running the project, make sure you have the following installed:



\- Python 3

\- Wireshark

\- TShark

\- PyShark library



Install PyShark using:



pip install pyshark

\---

\## Important Note



This project uses live packet capturing, so you may need to run PyCharm or the terminal as Administrator on Windows.



Also, make sure that Wireshark and TShark are installed correctly on your device.



\---



\## Example Output



text

Starting Network Packet Analyzer...



\----------------------------------------

Packet Number: 1

Protocol: TCP

Length: 66 bytes

Source IP: 192.168.1.5

Destination IP: 142.250.200.14

Source Port: 51522

Destination Port: 443

```



\---



\## What I Learned



Through this project, I practiced:



\- Working with Python libraries

\- Using PyShark for packet capturing

\- Reading packet details

\- Understanding IP addresses and ports

\- Handling different packet types

\- Building a small cybersecurity/networking project



\---





\## Disclaimer



This project is created for educational purposes only.



It should only be used on networks that you own or have permission to monitor.

