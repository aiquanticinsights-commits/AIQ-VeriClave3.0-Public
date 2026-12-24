# Architecture Overview

The public SDK is a thin client that communicates with the proprietary Core
over HTTPS/REST. They are independently developed and deployed.

## System boundary

```
+---------------------+     HTTPS/REST (versioned API v1)     +---------------------+
|   Public SDK        |                                     |   Proprietary Core   |
|  (Apache-2.0)       |   Bearer session token              |   (EULA, private)   |
|                     |                                     |                     |
|  VericlaveClient    |  <================================>  |  Experience API      |
|  Pydantic DTOs      |                                     |  /auth, /health      |
|  CLI (vericlave-sdk)|                                     |  /runs, /evidence    |
|  Schemas (JSON)     |                                     |  /review, /package   |
|                     |                                     |  /db/* (INTERNAL)    |
+---------------------+                                     +---------------------+
         ^                                                         ^
         |                                                         |
   External developer                                         Internal Core team
   (open-source SDK)                                          (proprietary)
```

## Key design principles

1. **No internal imports** — the SDK does not import from `vericlave3.*`.
2. **Independently buildable** — the SDK has its own packaging, tests, and CI.
3. **Stable DTOs** — public data models are defined in the SDK, mirroring Core response shapes.
4. **Read-only client** — the SDK cannot modify verdicts, manifests, ledger records, or bypass approvals.
5. **Versioned contract** — SDK and Core versions are independent; incompatible major versions are rejected.

## Component responsibility

| Component | Responsibility |
|-----------|----------------|
| SDK | HTTP transport, auth token management, request/response serialization, input validation, error mapping, CLI |
| Core | Authentication, RBAC, job orchestration, RTL simulation, evidence ledger, AI analysis, reporting, file lifecycle |
