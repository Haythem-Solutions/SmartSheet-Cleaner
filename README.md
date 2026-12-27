# SmartSheet Cleaner

I'm learning Python automation, and this is my first portfolio project. It's a small tool that cleans up a messy CSV file (a spreadsheet saved as plain text) and reports exactly what it changed.

I planned what the tool should do and used Claude, an AI assistant, to help me build and test it. All the people and orders in the sample data are fictional.

## Why I chose this project

Spreadsheets often contain repeated rows, stray spaces and inconsistent headings. Fixing them by hand is slow, and mistakes are easy to miss. I wanted a tool that does the repetitive part and shows what it changed.

## What it does

- Tidies the column names, for example `' Full Name '` becomes `full_name`
- Removes spaces from the start and end of every cell
- Makes email addresses lowercase
- Removes rows that are fully identical after cleaning
- Counts missing values in each column
- Saves a cleaned CSV and a text report, and leaves the original file unchanged

## Example

Before:

```csv
Customer ID, Full Name ,EMAIL Address,Phone Number,City ,Order Total
101, Sarah Ahmed ,SARAH.AHMED@Example.com,07700 900101,London,120.50
```

After:

```csv
customer_id,full_name,email_address,phone_number,city,order_total
101,Sarah Ahmed,sarah.ahmed@example.com,07700 900101,London,120.50
```

Results for my sample file:

| Check | Result |
|---|---:|
| Rows before cleaning | 11 |
| Duplicate rows removed | 3 |
| Rows after cleaning | 8 |
| Cells with spaces fixed | 8 |
| Emails made lowercase | 5 |

This is what the tool prints when I run it:

![SmartSheet Cleaner report showing 11 rows before cleaning, 3 duplicates removed and 8 rows after](screenshot.png)

The full files are [input.csv](input.csv), [cleaned_output.csv](cleaned_output.csv) and [cleaning_report.txt](cleaning_report.txt).

## How to run it

You need Python 3.11 or newer.

1. Install pandas, the library that handles the table:

   ```
   python -m pip install pandas
   ```

2. Put your CSV file in this folder and name it `input.csv`.
3. Run the tool:

   ```
   python cleaner.py
   ```

The results are saved as `cleaned_output.csv` and `cleaning_report.txt`. Running it again replaces both files.

## What it does not do

- It does not guess that two similar rows are the same customer. In my sample data, `Sarah Ahmed` and `sarah ahmed` are both kept for customer 107, because the names are not identical. I would agree a matching rule, such as customer ID or email, with the owner of the data first.
- It reads one CSV file at a time, not Excel files.
- It reports missing values but does not fill them in.
- It does not fix dates, phone numbers or badly broken CSV files.

## Built with

Python and [pandas](https://pandas.pydata.org/), with AI assistance from Claude.
