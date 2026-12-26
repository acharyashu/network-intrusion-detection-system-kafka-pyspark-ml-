import json, time
from kafka import KafkaProducer
from capture import features

producer = KafkaProducer(bootstrap_servers="localhost:9092",
                         value_serializer=lambda v: json.dumps(v).encode())
while True:
    packets, syn, ports = features()
    data = {"time": time.strftime("%H:%M:%S"), "packets": packets,
            "syn": syn, "ports": ports}
    producer.send("network", data)
    producer.flush()
    print("Sent:", data)
