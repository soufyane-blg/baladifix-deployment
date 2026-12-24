
## 1. Architecture Diagram

```mermaid
graph TD
    U[User] --> W[Django REST API]

    subgraph Docker Compose
        W --> H[Health Endpoint]
        W --> M[Metrics Endpoint]
        P[Prometheus] -->|Scrapes| M
        G[Grafana] -->|Queries| P
    end

    subgraph CI Pipeline
        R[GitHub Repository] --> A[GitHub Actions]
        A --> T[Ruff and Django Tests]
        T --> B[Docker Image Build]
    end
```

