# Historical Data Model

A **Historical Data Model** is a database model designed to track and manage **changes to data over time**, preserving past states of information rather than just the current state.

## Key Characteristics:
- **Temporal aspects** – Every fact is associated with a time interval (valid time, transaction time, or both).
- **No destructive updates** – When data changes, the old version is retained with an end timestamp; new version gets a start timestamp.
- **Bitemporal support** – Can track both *when the data was true in reality* (valid time) and *when it was stored in the database* (transaction time).

## Common Implementations:
- **Slowly Changing Dimensions (SCD)** in Data Warehousing (Type 2, Type 6)
- **Temporal Tables** in SQL:2011 (PERIOD FOR SYSTEM_TIME)
- **Time Series Databases** (e.g., InfluxDB)
- **Audit logs / Journaled file systems**

## Example:
| EmployeeID | Salary | ValidFrom | ValidTo   |
|------------|--------|-----------|-----------|
| 101        | 50000  | 2020-01-01| 2022-12-31|
| 101        | 55000  | 2023-01-01| 9999-12-31|

*Current salary = 55000, but history shows earlier salary for reporting on past periods.*

## Use Cases:
- Regulatory compliance (financial audits, medical records)
- Historical trend analysis
- "Point-in-time" queries ("What was Mr. X's salary on June 1, 2021?")
- Data versioning and rollback