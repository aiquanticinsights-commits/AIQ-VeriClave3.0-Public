# RTL Verification Workflow Example

This example demonstrates a representative RTL verification interaction using
synthetic, non-sensitive test data. No customer or proprietary design files
are included.

The workflow:
1. The Core simulates the design (proprietary, inside the Core binary)
2. The SDK queries run results
3. The SDK verifies evidence integrity
4. The SDK exports an evidence package

```python
from vericlave_client import VericlaveClient, ClientConfig

config = ClientConfig(
    core_url="http://127.0.0.1:8765",
    principal_id="alice",
    password="secret",
)
client = VericlaveClient(config)

# Authenticate
client.login(...)

# Query run results
runs = client.list_runs()
for run in runs:
    print(f"{run.run_id}: {run.status}")

# Verify evidence integrity
print(f"Evidence chain valid: {client.verify_evidence()}")

# Export evidence package (requires reviewer/admin role)
package = client.export_package("run-001")
```

The SDK cannot modify verdicts, sealed manifests, or evidence ledger records,
and cannot bypass approval controls. All write/verification-critical
operations remain Core-side.