from scapy.all import sniff, IP

print("Starting Network Packet Capture...")
print("Press Ctrl + C to stop\n")

def capture_packet(packet):
    if IP in packet:
        print("--------------------------------")
        print("Source IP      :", packet[IP].src)
        print("Destination IP :", packet[IP].dst)
        print("Protocol       :", packet[IP].proto)

sniff(prn=capture_packet, store=False)
