# Class Design

## 1. Medicine

**Responsibility:** Stores the basic information about a medicine.

**Attributes:**
- `id` (Integer): Unique ID.
- `name` (String): Medicine name, required.
- `active_ingredient` (String): Active ingredient.
- `strength` (String): Medicine strength.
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