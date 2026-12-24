# RTL Verification Example

Demonstrates a representative RTL verification interaction and how the
resulting verification status and evidence metadata are returned through the
public interface.

Files:
- `counter4_good.v` — known-good 4-bit up counter (synthetic)
- `tb_counter4_good.v` — testbench for the good counter (synthetic)
- `rtl_verification_workflow.py` — workflow example

All RTL and testbench files are synthetic, non-sensitive test data.

## Workflow

1. The Core simulates the design (proprietary, inside the Core binary)
2. The SDK queries run results via `/runs` and `/runs/{id}`
3. The SDK verifies evidence integrity via `/evidence/verify`
4. The SDK exports an evidence package via `/package/export`

```python
from vericlave_client import VericlaveClient, ClientConfig

config = ClientConfig(core_url="http://127.0.0.1:8765")
client = VericlaveClient(config)

# Login (credentials from environment or CLI)
client.login(...)

# Query run results
runs = client.list_runs()
for run in runs:
    print(f"{run.run_id}: {run.status}")

# Verify evidence integrity
print(f"Evidence valid: {client.verify_evidence()}")

# Export evidence package (requires reviewer/admin role)
package = client.export_package("run-001")
```

See `rtl_verification_workflow.py` for the complete example.