# Navigational vs. Non‑Navigational Data Models

## Navigational Data Models
Data is accessed by **following physical or logical pointers/links** from one record to another.

### Characteristics:
- Requires **knowledge of the structure** (paths, pointers, hierarchies).
- The application must **explicitly traverse** connections.
- Changing the structure often breaks applications.

### Examples:
- **Hierarchical Model** (IMS by IBM) – parent-child relationships with pointers; access via root → child → grandchild.
- **Network Model** (CODASYL) – record types connected via sets; can have many-to-many relationships using pointers.

### Analogy:
Like navigating a **linked list** or **graph** manually – start at a node, follow next pointers to reach desired data.

---

## Non‑Navigational Data Models
Data is accessed by **specifying *what* data is needed, not *how* to reach it**.

### Characteristics:
- **Declarative** queries (e.g., SQL – `SELECT ... WHERE`).
- The DBMS chooses the access path (indexes, joins, etc.).
- Data independence – changes in storage do not break queries.

### Examples:
- **Relational Model** (SQL databases)
- **Document stores** (MongoDB – queries with JSON, not pointer chasing)
- **Column-family** (Cassandra)

### Analogy:
Like using a **search engine** – describe what you want; the system figures out the best way to retrieve it.

---

## Comparison Summary:

| Aspect                | Navigational                         | Non‑Navigational                |
|-----------------------|--------------------------------------|----------------------------------|
| Query style           | Procedural (step-by-step pointers)   | Declarative (state conditions)   |
| Data independence     | Low – structure changes break code   | High – logical vs. physical      |
| Efficiency for simple | Very fast (direct pointer)           | Overhead of optimization         |
| Complexity for users  | High (must understand physical paths)| Low (focus on logic)             |
| Flexibility           | Rigid (hard to restructure)          | High (change schema safely)      |