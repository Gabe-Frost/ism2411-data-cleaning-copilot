<!--
Guidance for AI coding agents working in this repository.
Keep this file concise and concrete — only include patterns discoverable in the repo.
-->
# Copilot instructions — ism2411-data-cleaning-copilot

- Purpose: small data-cleaning utility that reads raw CSVs and writes processed CSVs.

- Key locations:
  - `src/data_cleaning.py` — primary (and currently sole) source for cleaning logic. Key functions found:
    - `load_data(file_path: str) -> pd.DataFrame`
    - `clean_column_names(df: DataFrame) -> DataFrame` (normalizes to lowercase, strips, replaces spaces and `-` with `_`)
    - `handle_missing_values(df: DataFrame) -> DataFrame` (present as a stub / partially implemented)
  - `Data/Raw/sales_data_raw.csv` — example raw input.
  - `Data/Processed/` — intended output folder for processed CSVs.

- Big picture / architecture:
  - This is a single-script repository: no package manifest, no tests, no CI files detected.
  - Data flow is simple: read CSV(s) from `Data/Raw/` → transform using pandas functions in `src/data_cleaning.py` → write CSV(s) to `Data/Processed/`.
  - The codebase favors small, named helper functions over a large monolithic script (e.g., `load_data`, `clean_column_names`). Follow that modular style when adding features.

- Observed conventions and patterns (follow these exactly):
  - Column normalization: column names should be lowercased, stripped, spaces -> `_`, and hyphens -> `_`. Example from code: `df.columns.str.strip().str.lower().str.replace(" ", "_").str.replace("-", "_")`.
  - Missing-value strategy (documented in comments): key numeric columns like `price` and `quantity` are expected to be present; the current intent is to drop rows missing those values rather than imputing.
  - Use `pandas` for transformations. The repo assumes `pandas` is available; if you add dependencies, also add a `requirements.txt`.

- Workflows & quick commands (no CI or runner present):
  - Interactive / ad-hoc run (recommended for development): import the file by path and exercise functions. Example from repository root:

```bash
python - <<'PY'
import importlib.util
spec = importlib.util.spec_from_file_location('data_cleaning','src/data_cleaning.py')
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)
df = dc.load_data('Data/Raw/sales_data_raw.csv')
df = dc.clean_column_names(df)
print(df.head())
PY
```

  - If you add a runnable CLI, place it inside `src/data_cleaning.py` under `if __name__ == '__main__':` so maintainers can run `python src/data_cleaning.py` from repo root.

- Integration points / external dependencies:
  - Only external library observed: `pandas`. No other external services or APIs are present.
  - Filesystem is the primary integration surface — read from `Data/Raw/`, write to `Data/Processed/`.

- Safe edits and common tasks for agents:
  - When implementing `handle_missing_values`, match the in-repo comment: drop rows missing `price` or `quantity` with `df.dropna(subset=['price','quantity'])` unless the PR documents a different approach.
  - Preserve the column-normalization chain rather than replacing it with a different convention.
  - If adding new scripts or tests, add a short `README.md` or `requirements.txt` so humans know how to run them.

- Files to inspect when changing behavior:
  - `src/data_cleaning.py` — source of truth for transformation logic
  - `Data/Raw/sales_data_raw.csv` — representative input to validate on
  - `Data/Processed/` — target directory for outputs; ensure new code writes here by default

- When unsure:
  - Don't invent new global conventions. Ask the repo owner before adding CI, packaging, or changing the persistent data layout.

- Next step for agent:
  - If asked to implement missing pieces, start by completing `handle_missing_values` and adding a small `if __name__ == '__main__'` runner that reads `Data/Raw/sales_data_raw.csv` and writes to `Data/Processed/` for quick manual verification.

Please review these instructions and tell me which parts are unclear or need more examples (small runnable examples are helpful).
