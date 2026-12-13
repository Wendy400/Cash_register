# Cash Register

## Description
A simple Python cash register program that allows users to add items, calculate totals, apply discounts, and remove the last transaction.

## Features
- Initialize a cash register with an optional discount.
- Add items with their prices and optional quantities.
- Automatically calculate the total cost.
- Apply percentage discounts to the total.
- Keep track of added items.
- Void the last transaction and update the total.

## Technologies Used
- Python 3
- Pytest (for testing)

## Getting Started

### 1. Clone the repository
```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory
```bash
cd Cash_register
```

### 3. Run the program
```bash
python3 cash_register.py
```

### 4. Run tests
```bash
pipenv run pytest
```

## Example
```python
from cash_register import CashRegister

register = CashRegister(20)

register.add_item("Laptop", 1000)
register.apply_discount()

print(register.total)
```

**Output:**
```text
After the discount, the total comes to $800.
800.0
```

## Author
Wendy Wahome