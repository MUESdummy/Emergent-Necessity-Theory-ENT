# Compare two offline SQLite snapshots

Use Python 3.11 or newer with SQLite 3.37 or newer. Give the command two independent, complete, closed UTF-8 database files from the same checkpoint. For a D1 SQL export, reconstruct the databases separately in a trusted offline environment first. Never point the tool at a running database, an SQL script or a shared directory with active writers.

```sh
python3 -B test_compare_sqlite.py
python3 -B compare_sqlite.py /private/source.sqlite /private/restored.sqlite
```

**PASS** with exit code 0 means both files passed SQLite integrity and foreign key checks, and all compared contents agreed. **FAIL** or any nonzero exit blocks acceptance. Output deliberately omits names, values, counts and fingerprints. Keep snapshots and diagnostic work private.

The command compares the application ID, user version, stored schema definitions and every declared row, including duplicate multiplicities and SQLite sequence tables when present. Row order is irrelevant. NULL, integers, binary64 floats, text and blobs are distinct. UTF-8 bytes, diacritics and embedded zero bytes must match. It holds one table's distinct rows in memory at a time.

Use ordinary standalone rollback-mode snapshots. Symbolic links, hard links, journal sidecars, WAL mode, virtual tables and databases without user tables are refused. Never discard sidecars to obtain a pass. Acquire a fresh consistent snapshot through the source's supported backup procedure.

This is a logical comparison. Implicit row IDs, physical layout, provider history, credentials and external files are outside scope. Explicit integer primary keys are included. Matching incomplete exports can still agree. Confirm source completeness and checkpoint identity independently. Before and after file checks cannot make a moving source consistent.
