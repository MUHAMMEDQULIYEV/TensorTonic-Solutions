# Data Types Overview

A route number and a passenger count may both look like whole numbers. Yet a route called 007 needs its leading zeros, while a count of 7 can take part in arithmetic. A column’s **dtype** describes how pandas stores its values. Its meaning still comes from the data.

## Inference uses the whole column

In this exercise, whole numbers normally give int64, a mix of whole numbers and decimals gives float64, and true or false values give bool. Text is stored as object under the conventions used here. A quoted route code remains text even when all its characters are digits.

A dtype belongs to the column as a whole. The numbers 7 and 7.0 have the same magnitude, but a list of integers and a list containing a float can lead to different inferred types. Inspect the column after pandas builds the table.

A distance column begins with 2 and 4. A third reading of 3.5 means the column needs to represent fractions. The first two entries can both be represented as decimals, so all three fit one floating-point column.

## A type count describes the fields

A timetable has four columns.

| Field | Inferred type |
| --- | --- |
| Route | object |
| Stops | int64 |
| Seats | int64 |
| Accessible | bool |

Two fields use int64, one uses object and one uses bool. The counts add to four. Adding another hundred journeys with the same kinds of values leaves that count unchanged.

## Common mistakes to avoid

- **Inspecting only the first entry** misses a fractional value farther down the column.
- **Converting the data before inspecting it** changes the very property being measured.
- **Counting cells of each type** makes the totals grow with the number of rows.