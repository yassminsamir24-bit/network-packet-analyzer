import asyncio
import os

asyncio.set_event_loop(asyncio.new_event_loop())

import pyshark

os.environ["PATH"] += r";C:\Program Files\Wireshark"

capture = pyshark.LiveCapture(interface="Wi-Fi")

print("Starting Network Packet Analyzer...\n")

packet_number = 1

try:
    for packet in capture.sniff_continuously(packet_count=20):
        print("=" * 60)
        print("Packet Number:", packet_number)
        print("Protocol:", packet.highest_layer)
        print("Length:", packet.length, "bytes")

        if hasattr(packet, "ip"):
            print("Source IP:", packet.ip.src)
            print("Destination IP:", packet.ip.dst)
        else:
            print("Source IP: Not available")
            print("Destination IP: Not available")

        if hasattr(packet, "tcp"):
            print("Source Port:", packet.tcp.srcport)
            print("Destination Port:", packet.tcp.dstport)
        elif hasattr(packet, "udp"):
            print("Source Port:", packet.udp.srcport)
            print("Destination Port:", packet.udp.dstport)
        else:
            print("Source Port: Not available")
            print("Destination Port: Not available")

        if hasattr(packet, "data"):
            print("Payload Data:", packet.data.data)
        elif hasattr(packet, "http") and hasattr(packet.http, "file_data"):
            print("Payload Data:", packet.http.file_data)
        else:
            print("Payload Data: Not available or encrypted")

        packet_number += 1

finally:
    capture.close()