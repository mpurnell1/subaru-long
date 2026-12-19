#!/usr/bin/env python3
"""Generate the README car status table from opendbc's Subaru values.py and cars.yaml.

Usage:
  scripts/generate_table.py --opendbc /path/to/opendbc
  scripts/generate_table.py --opendbc /path/to/opendbc --check
"""
import argparse
import os
import re
import sys
from pathlib import Path

import yaml

BEGIN_MARKER = "<!-- BEGIN:CAR_TABLE -->"
END_MARKER = "<!-- END:CAR_TABLE -->"
VALID_TUNES = ("Tuned", "Partly tuned", "Not yet tuned")


def load_opendbc_subaru(opendbc_path: Path):
  sys.path.insert(0, str(opendbc_path.resolve()))
  from opendbc.car.subaru.values import ANGLE_LKAS_CARS, CAR, LONG_TUNE, SubaruFlags
  return CAR, LONG_TUNE, ANGLE_LKAS_CARS, SubaruFlags


def group_car_docs(car_docs):
  """Combine Crosstrek and XV on the same platform into one 'Crosstrek (aka XV)' row."""
  rows = []
  by_model = {d.model: d.years for d in car_docs}
  used = set()
  for d in car_docs:
    if d.model in used:
      continue
    if d.model == "Crosstrek" and "XV" in by_model:
      rows.append(("Crosstrek (aka XV)", d.years))
      used.update({"Crosstrek", "XV"})
    else:
      rows.append((d.model, d.years))
      used.add(d.model)
  return rows


def start_year(years: str) -> int:
  m = re.search(r"\d{4}", years)
  return int(m.group(0)) if m else 0


def build_rows(opendbc_path: Path, meta: dict) -> list[tuple[str, str, str, str, str, str]]:
  CAR, LONG_TUNE, ANGLE_LKAS_CARS, SubaruFlags = load_opendbc_subaru(opendbc_path)

  known_names = {c.name for c in CAR}
  extra = set(meta.keys()) - known_names
  if extra:
    raise SystemExit(f"cars.yaml has unknown platforms: {sorted(extra)}")
  missing = known_names - set(meta.keys())
  if missing:
    raise SystemExit(f"cars.yaml is missing platforms from opendbc: {sorted(missing)}")

  rows = []
  for car in CAR:
    entry = meta[car.name] or {}
    flags = car.config.flags
    in_long = car in LONG_TUNE
    is_hybrid = bool(flags & SubaruFlags.HYBRID)
    is_gen2 = bool(flags & SubaruFlags.GLOBAL_GEN2)
    is_angle = bool(flags & SubaruFlags.LKAS_ANGLE)
    angle_supported = car in ANGLE_LKAS_CARS

    if in_long:
      long_status = "Ready"
      tune = entry.get("tune", "")
      if tune not in VALID_TUNES:
        raise SystemExit(f"{car.name} is in LONG_TUNE; cars.yaml must set tune to one of {VALID_TUNES}")
      aeb = entry.get("aeb", "Experimental")
    elif is_hybrid:
      long_status = "Not supported"
      tune = ""
      aeb = ""
    elif is_gen2:
      long_status = "Under investigation"
      tune = ""
      aeb = ""
    else:
      long_status = "Under investigation"
      tune = ""
      aeb = ""

    notes_by_model = entry.get("notes_by_model") or {}
    for model_name, doc_years in group_car_docs(car.config.car_docs):
      years_display = entry.get("years", doc_years)
      if model_name in notes_by_model:
        notes = notes_by_model[model_name]
      elif "notes" in entry:
        notes = entry["notes"]
      elif long_status == "Under investigation" and is_angle:
        if angle_supported:
          notes = f"Steering works on the {doc_years}, using the car's own cruise"
        else:
          notes = "Dashcam only"
      else:
        notes = ""

      rows.append((model_name, years_display, long_status, tune, aeb, notes))

  rows.sort(key=lambda r: (re.split(r"[,(]", r[0])[0].strip().lower(), start_year(r[1])))
  return rows


def format_table(rows: list[tuple[str, str, str, str, str, str]]) -> str:
  lines = [
    "| Model | Years | Longitudinal | Tune | AEB | Notes |",
    "|---|---|---|---|---|---|",
  ]
  for cols in rows:
    lines.append("| " + " | ".join(cols) + " |")
  return "\n".join(lines)


def replace_section(readme: str, table: str) -> str:
  pattern = re.compile(
    re.escape(BEGIN_MARKER) + r".*?" + re.escape(END_MARKER),
    re.DOTALL,
  )
  if not pattern.search(readme):
    raise SystemExit(f"README.md is missing {BEGIN_MARKER} / {END_MARKER} markers")
  replacement = f"{BEGIN_MARKER}\n{table}\n{END_MARKER}"
  return pattern.sub(replacement, readme, count=1)


def main() -> int:
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument(
    "--opendbc",
    default=os.environ.get("OPENDBC_PATH"),
    help="Path to opendbc checkout (or set OPENDBC_PATH)",
  )
  parser.add_argument("--check", action="store_true", help="Exit non-zero if README.md is out of date")
  args = parser.parse_args()

  if not args.opendbc:
    parser.error("pass --opendbc /path/to/opendbc or set OPENDBC_PATH")

  repo_root = Path(__file__).resolve().parent.parent
  meta = yaml.safe_load((repo_root / "cars.yaml").read_text())
  rows = build_rows(Path(args.opendbc), meta)
  table = format_table(rows)

  readme_path = repo_root / "README.md"
  current = readme_path.read_text()
  updated = replace_section(current, table)

  if args.check:
    if current != updated:
      print("README.md car status table is out of date. Run scripts/generate_table.py.", file=sys.stderr)
      return 1
    print(f"README.md car status table is up to date ({len(rows)} rows).")
    return 0

  readme_path.write_text(updated)
  print(f"Updated README.md car status table ({len(rows)} rows).")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
