# Pattern Generator and Number Analyzer

A simple, menu-driven Python program that generates a star pattern and
analyzes a range of integers.

## Features

The program provides three menu options:

1.  **Generate a Pattern** --- Prints a right-angled triangle made of
    asterisks (`*`). You choose the number of rows.
2.  **Analyze a Range of Numbers** --- Checks each integer in a range
    and reports whether it is even or odd. It also calculates the sum of
    all numbers in the range.
3.  **Exit** --- Ends the program.

## Requirements

-   Python 3.x
-   No external libraries are required.

## Getting Started

1.  Make sure Python 3 is installed.
2.  Save the program in a file named `pattern_generator.py`.
3.  Open a terminal or command prompt in the folder containing the file.
4.  Run:

``` bash
python pattern_generator.py
```

On some systems, you may need to use `python3` instead:

``` bash
python3 pattern_generator.py
```

## Example

``` text
Welcome to the Pattern Generator and Number Analyzer!

Select an option:
1. Generate a Pattern
2. Analyze a Range of Numbers
3. Exit
Enter your choice: 1
Enter the number of rows for the pattern: 4

Pattern:
*
**
***
****
```

Example number analysis:

``` text
Enter your choice: 2

Enter the start of the range: 1
Enter the end of the range: 5
Number 1 is Odd
Number 2 is Even
Number 3 is Odd
Number 4 is Even
Number 5 is Odd

Sum of all numbers from 1 to 5 is: 15
```

## How It Works

-   A `while` loop keeps displaying the menu until the user chooses to
    exit.
-   A `for` loop prints each row of the star pattern.
-   Another `for` loop visits every integer from the start value through
    the end value.
-   The modulo operator (`%`) checks whether a number is even
    (`num % 2 == 0`) or odd.
-   A running total calculates the sum of the selected range.

## Notes

-   Enter whole numbers when prompted for rows or range limits.
-   The range includes both the start and end values.
-   If the start value is greater than the end value, the
    number-analysis loop will not run and the sum will be `0`.

## Possible Improvements

-   Add input validation to handle non-numeric entries.
-   Reject zero or negative row counts if only positive-sized patterns
    are desired.
-   Add more pattern styles or number statistics.

## License

This project is available for personal learning and educational use. Add
a license file if you intend to distribute it under specific license
terms.
