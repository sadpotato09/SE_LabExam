# E-Learning Portal Enrollment System

A lightweight, interactive Command Line Interface (CLI) application demonstrating an E-Learning course enrollment system. It is designed to be highly robust, handling various invalid states gracefully via custom exception classes. The project also features built-in white-box and black-box test runners.

## Features

- **Entity Management**: Register students (with eligibility status) and create courses (with capacity and ID constraints).
- **Complex Enrollment Logic**: The `enrolStudent` feature handles complex validation logic, ensuring:
  - Valid and correctly-sized IDs.
  - Student and course existence.
  - Student eligibility and payment confirmation.
  - Capacity checks and duplicate enrollment prevention.
- **Interactive CLI Menu**: Manage the system entirely from the terminal.
- **Built-in Testing Suites**: Contains 30 comprehensive test cases verifying the enrollment logic using different software testing techniques.

## Prerequisites

- Python 3.x
- No external libraries (e.g., `pytest` is not required, as the application uses a custom built-in test runner).

## How to Run

Execute the script directly in your terminal:

```bash
python3 ranveer.py
```

Upon launching, you will be presented with the following interactive menu:

```text
  +------------------------------------+
  |     E-LEARNING PORTAL -- MENU     |
  +------------------------------------|
  |  1.  Add Student                   |
  |  2.  Add Course                    |
  |  3.  Enrol in Course               |
  |  4.  View All Students             |
  |  5.  View All Courses              |
  |  6.  View All Enrollments          |
  |  7.  Load Sample Data              |
  |  8.  Run White Box Tests (15)      |
  |  9.  Run Black Box Tests (15)      |
  |  0.  Exit                          |
  +------------------------------------+
```

> **Tip:** Start by selecting option **`7`** to load pre-populated sample data, then explore the viewing menus (`4`, `5`, `6`) to see how the data is structured.

## Testing

The script contains a built-in testing framework for the `enrolStudent` validation logic. You do not need `pytest` or `coverage` to run these tests. 

Simply select the test runners from the main menu:
- **`Option 8` (White Box Tests):** Runs 15 test cases verifying Statement Coverage, Branch Coverage, Path Coverage, and Condition Coverage.
- **`Option 9` (Black Box Tests):** Runs 15 test cases applying Equivalence Class Partitioning (ECP) and Boundary Value Analysis (BVA).

The CLI will output a detailed breakdown for each test, including the expected result, the actual output, and the exact testing technique used.

## Architecture

- **Custom Exceptions**: Defines exceptions like `CourseNotFoundError`, `EligibilityError`, `CourseFullError`, and `PaymentError` to handle edge cases cleanly.
- **Entities**: `Student`, `Course`, and `Enrollment` models.
- **Portal (Controller)**: The `ELearningPortal` class acts as the centralized repository for the in-memory data, managing state and housing the core business logic.
