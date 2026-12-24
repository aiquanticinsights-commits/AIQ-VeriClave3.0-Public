# API Reference

## `VericlaveClient`

```python
class VericlaveClient:
    def __init__(self, config: ClientConfig | None = None)
    def login(self, request: LoginRequest) -> LoginResponse
    def health(self) -> HealthResponse
    def list_runs(self) -> list[RunSummary]
    def get_run(self, run_id: str) -> dict
    def get_run_report(self, run_id: str) -> dict
    def list_tests(self, run_id: str) -> list[TestCaseSummary]
    def list_evidence(self) -> list[EvidenceRecordSummary]
    def verify_evidence(self) -> bool
    def list_evidence_chain(self) -> list[EvidenceRecordSummary]
    def get_coverage_summary(self) -> dict
    def export_package(self, run_id: str) -> bytes
    def list_review_queue(self) -> list[RunSummary]
    def signoff(self, request: SignoffRequest) -> SignoffResponse
    def bulk_signoff(self, request: BulkSignoffRequest) -> BulkSignoffResponse
    def clear_session(self) -> None
```

## Data-transfer objects

| Type | Purpose |
|------|---------|
| `LoginRequest` | Credentials for `/auth/login` |
| `LoginResponse` | Session result from `/auth/login` |
| `HealthResponse` | Health status from `/health` |
| `RunSummary` | Run summary from `/runs` |
| `TestCaseSummary` | Test case result from `/runs/{id}/tests` |
| `EvidenceRecordSummary` | Evidence record from `/evidence` |
| `SignoffRequest` | Signoff decision for `/review/signoff` |
| `SignoffResponse` | Signoff confirmation |
| `BulkSignoffRequest` | Bulk signoff for `/review/bulk-signoff` |
| `BulkSignoffResponse` | Bulk signoff results |
| `ClientConfig` | SDK configuration |

## Exceptions

| Exception | HTTP status | Meaning |
|-----------|-------------|---------|
| `AuthError` | 401 | No valid session / expired |
| `PermissionError` | 403 | Insufficient role / project access |
| `NotFoundError` | 404 | Resource not found |
| `ValidationError` | 400/422 | Request/response validation failure |
| `ConflictError` | 409 | Duplicate/conflict |
| `ServiceUnavailableError` | 429/503 | Core unreachable / rate limited |
| `ServerError` | 5xx | Internal Core error |
| `UnsupportedApiVersionError` | — | Core API major version unsupported |

## Schema files

JSON Schema snapshots live in `schemas/requests/` and `schemas/responses/`.
These are generated from the Core's OpenAPI spec and must be regenerated on
each Core release.

## Endpoint contract

The SDK exposes the following Core endpoints:

| Method | Path | Auth | Role |
|--------|------|------|------|
| POST | /auth/login | No | — |
| GET | /auth/me | Yes | any |
| POST | /auth/logout | Yes | any |
| GET | /health | No | — |
| GET | /health/db | Yes | any |
| GET | /runs | Yes | project member |
| GET | /runs/{run_id} | Yes | project member |
| GET | /runs/{run_id}/report | Yes | project member |
| GET | /runs/{run_id}/tests | Yes | project member |
| GET | /evidence | Yes | project member |
| GET | /evidence/verify | Yes | project member |
| GET | /evidence/chain | Yes | project member |
| GET | /coverage/summary | Yes | project member |
| GET | /package/export | Yes | verification-lead/admin |
| GET | /review/queue | Yes | project member |
| POST | /review/signoff | Yes | verification-lead/admin |
| POST | /review/bulk-signoff | Yes | verification-lead/admin |

The `/db/*` operational endpoints are NOT part of the public SDK contract.