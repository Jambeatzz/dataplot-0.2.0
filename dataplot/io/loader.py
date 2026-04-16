"""
IO – load data from CSV, Excel (.xlsx/.xls) and Apple Numbers files.
"""

from __future__ import annotations
from pathlib import Path
import pandas as pd


SUPPORTED = {
    ".csv": "_load_csv",
    ".tsv": "_load_csv",
    ".xlsx": "_load_excel",
    ".xls": "_load_excel",
    ".xlsm": "_load_excel",
    ".numbers": "_load_numbers",
}


def load_data(path: str | Path, sheet: int | str = 0, **kwargs) -> pd.DataFrame:
    """
    Load a data file into a DataFrame.

    Supported formats: CSV, TSV, Excel (.xlsx/.xls/.xlsm), Apple Numbers.

    Parameters
    ----------
    path   : file path
    sheet  : sheet name or index (Excel / Numbers only)
    kwargs : forwarded to the underlying reader
    """
    path = Path(path)
    suffix = path.suffix.lower()

    if suffix not in SUPPORTED:
        raise ValueError(
            f"Unsupported file type '{suffix}'. "
            f"Supported: {', '.join(SUPPORTED)}"
        )

    loader = globals()[SUPPORTED[suffix]]
    df = loader(path, sheet=sheet, **kwargs)
    _report(df, path)
    return df


# ── format-specific loaders ──────────────────────────────────────────────────

def _load_csv(path: Path, sheet=0, **kwargs) -> pd.DataFrame:
    # auto-detect separator
    with open(path, "r", errors="replace") as f:
        sample = f.read(4096)
    sep = "," if sample.count(",") >= sample.count(";") else ";"
    return pd.read_csv(path, sep=sep, **kwargs)


def _load_excel(path: Path, sheet=0, **kwargs) -> pd.DataFrame:
    return pd.read_excel(path, sheet_name=sheet, **kwargs)


def _load_numbers(path: Path, sheet=0, **kwargs) -> pd.DataFrame:
    """
    Apple Numbers: export to CSV first (via applescript or numbers-parser).
    Falls back to numbers-parser library if available.
    """
    try:
        from numbers_parser import Document  # pip install numbers-parser
        doc = Document(str(path))
        sheets = doc.sheets
        sh = sheets[sheet] if isinstance(sheet, int) else next(s for s in sheets if s.name == sheet)
        table = sh.tables[0]
        rows = [[cell.value for cell in row] for row in table.iter_rows()]
        headers = rows[0]
        return pd.DataFrame(rows[1:], columns=headers)
    except ImportError:
        raise ImportError(
            "Reading .numbers files requires 'numbers-parser'.\n"
            "Install it with:  pip install numbers-parser\n"
            "Or export your file to CSV/Excel first."
        )


# ── utility ──────────────────────────────────────────────────────────────────

def _report(df: pd.DataFrame, path: Path) -> None:
    print(f"Loaded '{path.name}'  →  {len(df):,} rows × {len(df.columns)} columns")
    print(f"Columns: {list(df.columns)}")
