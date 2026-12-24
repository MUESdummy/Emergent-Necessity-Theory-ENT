# Compare two offline SQLite snapshots

Use Python 3.11 or newer with SQLite 3.37 or newer. Give the command two independent, complete, closed UTF-8 database files from the same checkpoint. For a D1 SQL export, reconstruct the databases separately in a trusted offline environment first. Never point the tool at a running database, an SQL script or a shared directory with active writers.

```sh
python3 -B test_compare_sqlite.py
python3 -B compare_sqlite.py /private/source.sqlite /private/restored.sqlite
```

**PASS** with exit code 0 means both files passed SQLite integrity and foreign key checks, and all compared contents agreed. **FAIL** or any nonzero exit blocks acceptance. Output deliberately omits names, values, counts and fingerprints. Keep snapshots and diagnostic work private.

The command compares the application ID, user version, stored schema definitions and every declared row, including duplicate multiplicities and SQLite sequence tables when present. Row order is irrelevant. NULL, integers, binary64 floats, text and blobs are distinct. UTF-8 bytes, diacritics and embedded zero bytes must match. For a non-null primary key, the checker streams rows in binary key order when both query plans avoid a temporary sort. With a missing key, a nullable key containing NULL, or a plan requiring a sort, the default counts each distinct typed row in memory.

Use ordinary standalone rollback-mode snapshots. Symbolic links, hard links, journal sidecars, WAL mode, virtual tables and databases without user tables are refused. Never discard sidecars to obtain a pass. Acquire a fresh consistent snapshot through the source's supported backup procedure.

This is a logical comparison. Implicit row IDs, physical layout, provider history, credentials and external files are outside scope. Explicit integer primary keys are included. Matching incomplete exports can still agree. Confirm source completeness and checkpoint identity independently. Before and after file checks cannot make a moving source consistent.

## Large tables

For a large table without a usable key, opt in to a protected working directory on a trusted encrypted volume. The directory must belong to you and deny group and other access. Use a private location outside both snapshots. Allow room for the distinct values, index pages and journal.

```sh
python3 -B compare_sqlite.py --scratch /private/working /private/source.sqlite /private/restored.sqlite
```

The temporary SQLite index contains complete field values. Each row includes type markers and lengths for variable fields. The checker adds one count for each original row and subtracts one for each restored row. Any nonzero count fails. The temporary directory is removed on normal exit. An interruption can leave sensitive files. Keep the volume protected. Any crash, missing result or nonzero exit requires investigation.

From this directory, run `python3 -B load_trial.py compare_sqlite.py` to repeat the synthetic million-row primary-key test on Linux. It compares a fresh backup, removes one Arabic diacritic, tests a separate one-step floating-point change and restores the values. Two intentional mismatches should produce FAIL inside the report. The script exits unsuccessfully if any observed verdict differs from the expected one. It records the tested checker digest and measures this local workload only.
