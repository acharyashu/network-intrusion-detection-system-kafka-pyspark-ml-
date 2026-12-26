from scapy.all import sniff, IP, TCP

def features():
    """5 seconds of traffic -> [packets, new connections, ports]"""
    pkts = sniff(filter="ip", timeout=5)
    syn = [p for p in pkts if TCP in p and p[TCP].flags == "S"]
    return [len(pkts), len(syn), len({p[TCP].dport for p in syn})]

if __name__ == "__main__":
    while True:
        print(features())
