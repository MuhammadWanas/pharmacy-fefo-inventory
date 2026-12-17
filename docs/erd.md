# Database ERD

## ER Diagram

```mermaid
erDiagram
    MEDICINES ||--o{ BATCHES : has
    BATCHES ||--o{ STOCK_MOVEMENTS : has

    MEDICINES {
        INTEGER id PK
        TEXT name
        TEXT active_ingredient
        TEXT strength
        TEXT dosage_form
    }

    BATCHES {
        INTEGER id PK
        INTEGER medicine_id FK
        TEXT batch_number
        DATE received_date
        DATE expiry_date
        INTEGER initial_quantity
        INTEGER available_quantity
    }

    STOCK_MOVEMENTS {
        INTEGER id PK
        INTEGER batch_id FK
        UUID operation_id
        TEXT movement_type
        INTEGER quantity
        TIMESTAMP occurred_at
    }
```

## Tables

`id` columns are `GENERATED ALWAYS AS IDENTITY` (PostgreSQL auto-increment).

### medicines

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | PK |
| name | TEXT | NOT NULL, CHECK (length(trim(name)) > 0) |
| active_ingredient | TEXT | Optional |
| strength | TEXT | Optional |
| dosage_form | TEXT | Optional |

### batches

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | PK |
| medicine_id | INTEGER | FK -> medicines(id), NOT NULL, ON DELETE RESTRICT |
| batch_number | TEXT | NOT NULL |
| received_date | DATE | NOT NULL |
| expiry_date | DATE | NOT NULL |
| initial_quantity | INTEGER | NOT NULL, CHECK (initial_quantity > 0) |
| available_quantity | INTEGER | NOT NULL, CHECK (available_quantity >= 0 AND available_quantity <= initial_quantity) |

Table-level constraints:
- UNIQUE (medicine_id, batch_number)
- CHECK (expiry_date >= received_date)

### stock_movements

An append-only log: rows are inserted, never updated or deleted.

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | PK |
| batch_id | INTEGER | FK -> batches(id), NOT NULL, ON DELETE RESTRICT |
| operation_id | UUID | NOT NULL |
| movement_type | TEXT | NOT NULL, CHECK (movement_type IN ('RECEIPT', 'DISPENSE')) |
| quantity | INTEGER | NOT NULL, CHECK (quantity > 0) |
| occurred_at | TIMESTAMP | NOT NULL |

## Relationships

- One medicine has many batches (`batches.medicine_id`). A medicine with batches cannot be deleted.
- One batch has many stock movements (`stock_movements.batch_id`). A batch with movements cannot be deleted, because the log is history.
- `operation_id` is generated in Python (`uuid.uuid4()`) once per dispensing operation. A FEFO dispense that takes from 3 batches creates 3 rows sharing the same `operation_id`.