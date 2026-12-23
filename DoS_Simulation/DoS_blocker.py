import os
import time
import sys
from scapy.all import IP, sniff
from collections import defaultdict

THRESHOLD = 40
print(f"Threshold: {THRESHOLD}")

def packet_callback(packet):
    src_ip = packet[IP].src
    packet_count[src_ip] += 1
    current_time = time.time()
    time_interval = current_time - start_time[0]

    if time_interval >= 1:
        for ip, count in packet_count.items():
            packet_rate = count / time_interval

            if packet_rate > THRESHOLD and ip not in blocked_ips:
                print(f"Detected IP: {ip} | Packet Rate: {packet_rate}")

                blocked_ips.add(ip)

        packet_count.clear()
        start_time[0] = current_time


if __name__ == "__main__":
    packet_count = defaultdict(int)
    start_time = [time.time()]
    blocked_ips = set()

    print("Monitoring your Network Traffic.....")
    sniff(filter="ip", prn=packet_callback)
