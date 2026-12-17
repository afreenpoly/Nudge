# System boundaries

```mermaid
flowchart LR
  Browser[React on same origin] --> Flask
  Actions -->|authenticated POST| Flask
  Flask --> Rules[Pure calendar rules]
  Flask --> ORM[SQLAlchemy]
  ORM --> SQLite
  ORM --> Neon
  Flask --> Local[Local skill extraction]
  Flask -->|optional JD and skill names| Provider
```

```mermaid
erDiagram
  WORKSPACE ||--o{ APPLICATION : contains
  WORKSPACE ||--o{ SETTING : configures
  APPLICATION ||--o{ STAGE_EVENT : records
  APPLICATION ||--o{ FOLLOWUP : schedules
  WORKSPACE { int id PK
    string name }
  APPLICATION { int id PK
    int workspace_id FK
    string status
    date applied_date
    json match_reasons }
  STAGE_EVENT { int id PK
    int application_id FK
    string from_status
    string to_status
    datetime at }
  FOLLOWUP { int id PK
    int application_id FK
    date due_date
    string status
    string source_rule }
  SETTING { string key PK
    json value }
  CRON_RUN { int id PK
    datetime started_at
    datetime finished_at
    boolean ok
    json details }
```

The diagram shows key fields. Workspace-prefixed setting keys provide logical
ownership. Cron runs are service-wide. [Contracts and timing](DESIGN.md).

```mermaid
sequenceDiagram
  Browser->>Flask: Move scoped application
  Flask->>DB: Lock record and check status
  Flask->>Rules: Compute dates from local anchor
  Rules-->>Flask: Task kinds and dates
  Flask->>DB: Retire open tasks and save event and replacements
  DB-->>Flask: Commit
  Flask-->>Browser: Updated record
```
