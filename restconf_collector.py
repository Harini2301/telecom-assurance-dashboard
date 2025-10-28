import pandas as pd, random

def get_service_status():
    return {
        "service": "VoIP",
        "throughput_mbps": random.randint(70, 100),
        "status": random.choice(["UP", "DOWN"])
    }

data = [get_service_status() for _ in range(10)]
df = pd.DataFrame(data)
df.to_csv("restconf_data.csv", index=False)
print("✅ Saved RESTCONF data to restconf_data.csv")
