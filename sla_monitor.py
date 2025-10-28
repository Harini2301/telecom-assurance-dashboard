import pandas as pd

snmp = pd.read_csv("snmp_data.csv")
sla_rules = {"latency_ms": 200, "packet_loss": 2, "uptime_percent": 99}

def check_sla(row):
    if (row["latency_ms"] > sla_rules["latency_ms"] or
        row["packet_loss"] > sla_rules["packet_loss"] or
        row["uptime_percent"] < sla_rules["uptime_percent"]):
        return "Violated"
    else:
        return "Compliant"

snmp["SLA_Status"] = snmp.apply(check_sla, axis=1)
snmp.to_csv("sla_results.csv", index=False)
print(snmp[["device", "latency_ms", "packet_loss", "uptime_percent", "SLA_Status"]])
