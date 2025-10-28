import time, random, pandas as pd

def get_snmp_metrics():
    """Simulate SNMP device metrics"""
    return {
        "device": "Router1",
        "latency_ms": random.randint(50, 400),
        "packet_loss": round(random.uniform(0, 5), 2),
        "cpu_usage": random.randint(10, 90),
        "uptime_percent": round(random.uniform(95, 100), 2)
    }

all_data = []

for _ in range(10):  # collect 10 samples
    data = get_snmp_metrics()
    print("Collected:", data)
    all_data.append(data)
    time.sleep(1)

# Save to CSV so others can use it
df = pd.DataFrame(all_data)
df.to_csv("snmp_data.csv", index=False)
print("✅ Saved SNMP data to snmp_data.csv")
