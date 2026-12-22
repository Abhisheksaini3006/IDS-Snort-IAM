# Snort alert enrichment lab

A small offline lab for reviewing Snort fast alerts and annotating source IPs with optional, manually supplied lab labels. An IP label does not establish a person's identity. This project does not implement an IAM provider or automatic blocking.

## Contents

- `config/snort.lua` — example Snort 3 configuration. Adjust the network and rule path for your installation.
- `config/local.rules` — broad educational alerts for ICMP and selected ports. These do not establish that traffic is malicious.
- `IAM-Detection.py` — reads fast-alert records and emits JSON lines for recognized IPv4 source endpoints.

## Try the parser

Python 3 is required. Use synthetic data while testing.

```bash
printf '%s\n' '{TCP} 192.0.2.1:1234 -> 198.51.100.2:22' | python3 IAM-Detection.py --alerts -
python3 IAM-Detection.py --alerts /path/to/alert_fast.txt --labels labels.json
```

An optional `labels.json` can contain `{"192.0.2.1": "lab workstation"}`. Labels are exact IP matches and can become stale. Unknown addresses have a null label. IPv6 and other alert formats are currently skipped.

## Lab setup and limitations

Use an isolated network you own or have permission to monitor. Install Snort 3 separately, set `HOME_NET` and the local rules path in the example configuration, and validate it with your installed Snort version. The parser reads existing files once. It does not verify users, detect ARP spoofing or enforce firewall rules. Production use would require authenticated identity telemetry, tuned detections and audited response policies.
