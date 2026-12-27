"""SmartSheet Cleaner: tidies a CSV file and reports what it changed."""

from pathlib import Path

import pandas as pd

# The files live in the same folder as this script.
PROJECT_FOLDER = Path(__file__).parent
INPUT_FILE = PROJECT_FOLDER / "input.csv"
OUTPUT_FILE = PROJECT_FOLDER / "cleaned_output.csv"
REPORT_FILE = PROJECT_FOLDER / "cleaning_report.txt"


def clean_column_name(name):
    """Turn a heading like ' Full Name ' into 'full_name'."""
    return "_".join(name.strip().lower().split())


def count_changes(before, after):
    """Count the cells that are different in two tables of the same size."""
    return int((before != after).sum().sum())


def clean_data(df):
    """Return a cleaned copy of the table and a dictionary of what changed."""
    stats = {"rows_before": len(df)}

    # 1. Standardise the column names.
    old_names = list(df.columns)
    new_names = [clean_column_name(name) for name in old_names]
    if len(set(new_names)) != len(new_names):
        raise ValueError(f"Two columns would end up with the same name: {new_names}")
    df = df.set_axis(new_names, axis="columns")
    stats["renamed"] = [
        (old, new) for old, new in zip(old_names, new_names) if old != new
    ]

    # 2. Remove spaces from the start and end of every cell.
    trimmed = df.apply(lambda column: column.str.strip())
    stats["cells_trimmed"] = count_changes(df, trimmed)
    df = trimmed

    # 3. Make emails lowercase, in any column with "email" in its name.
    lowered = df.copy()
    for name in lowered.columns:
        if "email" in name:
            lowered[name] = lowered[name].str.lower()
    stats["emails_lowercased"] = count_changes(df, lowered)
    df = lowered

    # 4. Remove repeated rows. This comes last because two rows may only
    #    match once their spaces and capital letters have been fixed.
    df = df.drop_duplicates()
    stats["rows_after"] = len(df)
    stats["duplicates_removed"] = stats["rows_before"] - stats["rows_after"]

    # 5. Count the empty cells. They are reported, not filled in.
    stats["missing"] = {name: int((df[name] == "").sum()) for name in df.columns}

    return df, stats


def build_report(stats):
    """Turn the numbers into readable text."""
    lines = [
        "SMARTSHEET CLEANER REPORT",
        "=========================",
        f"Rows before cleaning:     {stats['rows_before']}",
        f"Duplicate rows removed:   {stats['duplicates_removed']}",
        f"Rows after cleaning:      {stats['rows_after']}",
        f"Cells with spaces fixed:  {stats['cells_trimmed']}",
        f"Emails made lowercase:    {stats['emails_lowercased']}",
        "",
        "Columns renamed:",
    ]
    lines += [f"  '{old}' -> '{new}'" for old, new in stats["renamed"]] or ["  None"]

    lines += ["", "Missing values left in the cleaned file:"]
    lines += [
        f"  {name}: {count}" for name, count in stats["missing"].items() if count > 0
    ] or ["  None"]

    return "\n".join(lines) + "\n"


def main():
    if not INPUT_FILE.exists():
        print(f"Could not find {INPUT_FILE.name} in {PROJECT_FOLDER}")
        return

    # dtype=str keeps values as typed, so 120.50 does not become 120.5.
    # keep_default_na=False keeps empty cells as empty text.
    df = pd.read_csv(INPUT_FILE, dtype=str, keep_default_na=False)

    cleaned, stats = clean_data(df)
    report = build_report(stats)

    cleaned.to_csv(OUTPUT_FILE, index=False)
    REPORT_FILE.write_text(report, encoding="utf-8")

    print(report)
    print(f"Saved {OUTPUT_FILE.name} and {REPORT_FILE.name}")


# Run main() only when this file is started directly, like Java's main method.
if __name__ == "__main__":
    main()
