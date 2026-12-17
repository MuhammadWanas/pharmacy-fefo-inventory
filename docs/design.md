# Class Design

## 1. Medicine

**Responsibility:** Stores the basic information about a medicine.

**Attributes:**
- `id` (Integer): Unique ID.
- `name` (String): Medicine name, required.
- `active_ingredient` (String): Active ingredient.
- `strength` (String): Medicine strength.# Class Design

## Layer rules
- `models` know nothing about `services`, `database` or `cli`.
- `services` use models, and receive their data as arguments (never query the database directly).
- `database` (repositories) will load and save models in Phase 5.

## 1. Medicine

**Responsibility:** Holds the basic information about a medicine.

**Attributes:**
- `id` (int | None): Assigned by the database; `None` before saving.
- `name` (str): Required, cannot be empty or only spaces.
- `active_ingredient` (str)
- `strength` (str): e.g. "500mg".
- `dosage_form` (str): e.g. "tablet", "syrup".

**Validation:** `name` is stripped and must not be empty.

**Methods:** `__repr__()` only. Loading its batches is the repository's job.

**Relationships:** One Medicine has many Batches (linked by `Batch.medicine_id`).

## 2. Batch

**Responsibility:** Represents one received batch: its quantity and expiry date.

**Attributes:**
- `id` (int | None)
- `medicine_id` (int): Reference to the medicine (an id, not a Medicine object).
- `batch_number` (str)
- `received_date` (date)
- `expiry_date` (date)
- `initial_quantity` (int)
- `available_quantity` (int)

**Validation:**
- `batch_number` is required.
- `initial_quantity` must be greater than zero.
- `available_quantity` cannot be negative and cannot exceed `initial_quantity`.
- `expiry_date` cannot be earlier than `received_date`.

**Methods:**
- `is_expired(today: date) -> bool`: True if `expiry_date < today` (a batch is usable through its expiry date). `today` is passed in, so tests don't depend on the real date.
- `reduce_quantity(amount: int) -> None`: Decreases `available_quantity`. Raises `ValueError` if `amount <= 0` or `amount > available_quantity`.
- `__lt__(other)`: Orders by `(expiry_date, received_date)`: earliest expiry first; on a tie, the older received batch first.
- `__repr__()`

**Relationships:** Each Batch belongs to one Medicine.

## 3. DispensingService

**Responsibility:** Dispenses a requested quantity of one medicine using FEFO.

**Methods:**
- `dispense(batches: list[Batch], quantity: int, today: date) -> list[tuple[Batch, int]]`
  Receives the batches of ONE medicine as input and returns what was taken from each batch.
  1. Raise `ValueError` if `quantity <= 0`.
  2. Keep only usable batches: not expired and `available_quantity > 0`.
  3. Sort them with `sorted()` (uses `Batch.__lt__`).
  4. If the total available is less than `quantity`, raise `InsufficientStockError` BEFORE changing any batch.
  5. Walk the sorted batches, take `min(batch.available_quantity, remaining)` from each via `reduce_quantity()`, until `remaining == 0`.

**Exceptions** (in `pharmacy_inventory/exceptions.py`):
- `InventoryError` (base class)
- `InsufficientStockError(InventoryError)`

**Relationships:** Uses Batch objects. It never talks to PostgreSQL; the repository (Phase 5) will load the batches and save the changes in one transaction.

## Design Questions

### Where should FEFO logic be placed?
Inside `DispensingService.dispense()`. It works on a plain list of `Batch` objects passed in, so tests only need to create batches in memory, with no PostgreSQL.

### Do we need inheritance?
Not between the models: a Batch is not a Medicine, so composition (linking by `medicine_id`) is enough.
One good use: exceptions. `InsufficientStockError` is an `InventoryError`, so the CLI can catch `InventoryError` once to handle all our errors.

## Open points (decide later)
- Reports (stock balance, near-expiry, expired) are planned for Phase 7.
- `dosage_form` (String): Such as tablet or syrup.

**Methods:**
- `update_details()`: Updates medicine information.
- `get_batches()`: Gets all batches of this medicine.

**Relationships:**
- One Medicine can have multiple Batches.

## 2. Batch

**Responsibility:** Stores information about a specific batch, including its quantity and expiration date.

**Attributes:**
- `id` (Integer): Unique ID.
- `medicine` (Medicine): The medicine this batch belongs to.
- `batch_number` (String): Batch identification number.
- `received_date` (Date): Date the batch was received.
- `expiry_date` (Date): Expiration date.
- `initial_quantity` (Integer): Original quantity received.
- `available_quantity` (Integer): Current available quantity.

**Validation:**
- Quantities cannot be negative.
- Initial quantity must be greater than zero.
- Expiration date cannot be earlier than the received date.
- Batch number is required.

**Methods:**
- `is_expired()`: Checks if the batch has expired.
- `reduce_quantity()`: Reduces the available quantity after dispensing.

**Relationships:**
- Each Batch belongs to one Medicine.
- A Medicine can have multiple Batches.

## 3. DispensingService

**Responsibility:** Handles dispensing medicines from available batches.

**Methods:**
- `get_fefo_batches()`: Sorts available batches by expiration date.
- `dispense()`: Dispenses the requested quantity using FEFO.
- `validate_stock()`: Checks if enough stock is available.

**Relationships:**
- Uses Medicine and Batch objects.
- Selects batches and updates their quantities.

## Design Questions

### Where should FEFO logic be placed?

FEFO logic will be inside DispensingService because it is part of the dispensing process.

This also makes it possible to test FEFO without connecting to PostgreSQL.

### Do we need inheritance?

No, inheritance is not needed here.

Medicine and Batch have different responsibilities, and composition is enough to connect them. A Medicine has multiple Batches, and each Batch belongs to one Medicine.