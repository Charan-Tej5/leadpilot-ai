# LeadPilot Architecture

```mermaid
flowchart TD
    A["CSV Lead Data"] --> B["FastAPI Lead Ingestion"]
    B --> C["Data Cleaning & Validation"]
    C --> D["Duplicate Detection"]
    D --> E["ICP Qualification Engine"]
    E --> F["Lead Prioritization Engine"]
    F --> G["Personalized Outreach Generator"]
    G --> H["Structured API Response"]
```
