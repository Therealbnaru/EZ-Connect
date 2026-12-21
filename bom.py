"""Build the purchasing report from parts.csv with Python 3.9+."""
import csv
from decimal import Decimal
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "parts.csv").open(encoding="utf-8-sig", newline="") as src:
    rows = list(csv.DictReader(src))
seen = set()
total = Decimal(0)
pending = []
lines = []
for r in rows:
    key, status = r["id"], r["status"]
    qty, owned = int(r["qty"]), int(r["owned"])
    if not key or key in seen or not 0 <= owned <= qty or qty < 1:
        raise ValueError(f"Check identifier or quantity for {key}")
    seen.add(key)
    if status not in {"required", "optional", "candidate", "alternative"}:
        raise ValueError(f"Unknown status for {key}")
    price = Decimal(r["unit_usd"]) if r["unit_usd"] else None
    if price is not None and (not price.is_finite() or price < 0 or price.as_tuple().exponent < -2):
        raise ValueError(f"Invalid USD amount for {key}")
    url, item = r["source"], r["item"]
    if url:
        if not url.startswith("https://"):
            raise ValueError(f"Check source URL for {key}")
        item = f"[{item}]({url})"
    buy = qty - owned if status == "required" else 0
    cost = "-"
    if buy:
        if price is None:
            pending.append(key)
            cost = "TBD"
        else:
            total += price * buy
            cost = f"${price * buy:.2f}"
    unit = "-" if price is None else f"${price:.2f}"
    fields = [key, r["phase"], item, str(qty), str(owned), status, unit, str(buy), cost, r["note"]]
    lines.append("| " + " | ".join(x.replace("|", "&#124;") for x in fields) + " |")
report = [
    "# EZ Connect / Bill of materials", "",
    f"**Priced purchases remaining · USD ${total:.2f}** before tax and shipping.", "",
    "Unpriced required items · " + (", ".join(pending) or "None"), "",
    "Edit [parts.csv](parts.csv) to update this report. Only required quantities still missing count toward purchases. "
    "Candidates and alternatives await selection. Prices are manual snapshots. Pilot quantities describe a separate build.", "",
    "| ID | Phase | Item | Qty | Owned | Status | Unit | Buy | Cost | Notes |",
    "|---|---|---|---:|---:|---|---:|---:|---:|---|",
    *lines, ""
]
(root / "BOM.md").write_bytes("\n".join(report).encode())
