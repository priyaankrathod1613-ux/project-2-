# Pattern Generator and Number Analyzer

## Project Overview

The **Pattern Generator and Number Analyzer** is a beginner-level Python project. It uses loops, conditional statements, the `range()` function, and control statements to generate a pattern and analyze a range of numbers.

## Features

1. **Generate a Pattern**
   - Prints a right-angled triangle using `*`.
   - Asks the user to enter the number of rows.
   - Uses nested `for` loops.

2. **Analyze a Range of Numbers**
   - Asks the user to enter a starting and ending number.
   - Displays whether each number is odd or even.
   - Calculates the sum of all numbers in the selected range.
   - Uses a `for` loop and the `range()` function.

3. **Menu-Driven Interface**
   - Lets the user generate a pattern, analyze numbers, or exit.
   - Repeats the menu until the user chooses to exit or an invalid pattern row count stops the program.

## Python Concepts Used

- `while` loop: repeats the main menu.
- `for` loop: visits each row and each number in a range.
- Nested loops: control the rows and columns of the triangle.
- `range()`: generates the selected sequence of numbers.
- `if`, `elif`, and `else`: make decisions.
- `break`: exits the menu or stops the program when the pattern row count is invalid.
- `continue`: returns to the menu after an invalid choice or range.
- `pass`: acts as a placeholder for a future number-checking feature.
- Input validation: checks for a positive row count and a valid number range.

## Requirements

- Python 3.x

No external libraries are required.

## How to Run

1. Download or clone this repository.
2. Open the project folder in a terminal or code editor.
3. Run the following command:

```bash
python main.py
```

On some systems, you may need to use:

```bash
python3 main.py
```

## Example Output

```text
Welcome to the Pattern Generator and Number Analyzer!
This program can generate a right-angled triangle and analyze a range of numbers.

Select an option:
1. Generate a Pattern
2. Analyze a Range of Numbers
3. Exit
Enter your choice: 1
Enter the number of rows for the pattern: 5

Pattern:
*
**
***
****
*****

Select an option:
1. Generate a Pattern
2. Analyze a Range of Numbers
3. Exit
Enter your choice: 2

Enter the start of the range: 10
Enter the end of the range: 15

Number Analysis:
Number 10 is Even
Number 11 is Odd
Number 12 is Even
Number 13 is Odd
Number 14 is Even
Number 15 is Odd
Sum of all numbers from 10 to 15 is: 75

Select an option:
1. Generate a Pattern
2. Analyze a Range of Numbers
3. Exit
Enter your choice: 3
Exiting the program. Goodbye!
```

## Assumptions

- The user enters whole numbers for the row count and number range.
- The ending number is included in the analysis.
- The range is valid when the ending number is greater than or equal to the starting number.
- A positive row count is required to generate the triangle.
- If an invalid row count is entered, the program displays an error and stops, as required by the assignment example.

## Project Files

```text
pattern_generator_number_analyzer/
│
├── main.py
├── README.md
└── sample_output.txt
```

## Author

Created as a Python programming practice project.
