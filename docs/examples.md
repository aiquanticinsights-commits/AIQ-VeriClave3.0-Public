# Examples

## Example 1: Basic API integration

See `examples/basic_api_example/basic_integration.py`.

This example shows how to:
- Instantiate the client
- Log in with a principal id and password
- Check Core health
- List runs
- Verify evidence integrity

## Example 2: RTL verification workflow

See `examples/rtl_verification_example/`.

This example uses synthetic RTL (a 4-bit counter) to demonstrate a complete
verification interaction:
1. The Core simulates the design (proprietary, inside the Core binary)
2. The SDK queries the run results
3. The SDK verifies evidence integrity
4. The SDK exports an evidence package

The RTL and testbench are synthetic, non-sensitive test data. No customer or
proprietary design files are included.

## Verification integrity

The SDK cannot modify verdicts, sealed manifests, or evidence ledger records,
and cannot bypass approval controls. All write/verification-critical
operations remain Core-side.
