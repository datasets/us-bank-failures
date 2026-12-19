"""Build data/us-bank-failures.csv from archive/raw/failures.json (FDIC BankFind failures API).
    python3 scripts/build.py        (standard library only; run scripts/fetch.sh first)

One row per failed or assisted bank, oldest first. Dollar amounts are converted from the API's thousands of
dollars to dollars. Placeholder "0" values for acquirer name, city and state become empty.
Stops if the record count differs from the API's total or an id repeats.
"""
import csv, datetime, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Plain labels for the FDIC's resolution codes (FDIC failure_properties.yaml); OBAM is undocumented.
TRANSACTION = {"PA": "Purchase and assumption of all deposits", "P&A": "Purchase and assumption (deposits assumed not recorded)",
               "PI": "Purchase and assumption of insured deposits", "IDT": "Insured deposit transfer", "PO": "Payout to depositors",
               "A/A": "Assistance transaction", "MGR": "FSLIC management takeover", "DINB": "Deposit Insurance National Bank",
               "ABT": "Asset-backed transfer (FSLIC)", "REP": "Reprivatization (management takeover, then sale)", "OBAM": ""}
FIELDS = ["fdic_id", "name", "city", "state", "date", "year", "resolution", "transaction_code", "transaction_type", "insurance_fund", "charter_class",
          "total_assets_usd", "total_deposits_usd", "estimated_loss_usd", "acquirer", "acquirer_city", "acquirer_state", "cert"]


def fail(msg):
    raise SystemExit(f"build: {msg}")


raw = json.loads((ROOT / "archive" / "raw" / "failures.json").read_text())
recs = [x["data"] for x in raw["data"]]
if len(recs) != raw["meta"]["total"]:
    fail(f"{len(recs)} records, API says {raw['meta']['total']}")


def usd(v):
    return "" if v in (None, "") else str(int(round(float(v) * 1000)))


def blank0(v):
    return "" if v in (None, "", "0", 0) else str(v).strip()


out, seen = [], set()
for r in recs:
    if r["ID"] in seen:
        fail(f"repeated id {r['ID']}")
    seen.add(r["ID"])
    date = datetime.datetime.strptime(r["FAILDATE"], "%m/%d/%Y").date()
    if r["RESTYPE1"] not in TRANSACTION:
        fail(f"unknown transaction type {r['RESTYPE1']}")
    out.append({"fdic_id": r["ID"], "name": r["NAME"].strip(), "city": r["CITY"].strip(), "state": r["PSTALP"], "date": date.isoformat(),
                "year": date.year, "resolution": r["RESTYPE"].lower(), "transaction_code": r["RESTYPE1"], "transaction_type": TRANSACTION[r["RESTYPE1"]],
                "insurance_fund": r["SAVR"], "charter_class": r["CHCLASS1"], "total_assets_usd": usd(r["QBFASSET"]),
                "total_deposits_usd": usd(r["QBFDEP"]),
                # A 0 with "LCT not performed" in COMMENTS is a placeholder (loss not yet estimated), not a zero loss.
                "estimated_loss_usd": "" if not r["COST"] and "LCT not performed" in (r["COMMENTS"] or "") else usd(r["COST"]), "acquirer": blank0(r["BIDNAME"]),
                "acquirer_city": blank0(r["BIDCITY"]), "acquirer_state": blank0(r["BIDSTATE"]), "cert": blank0(r["CERT"])})
out.sort(key=lambda r: (r["date"], int(r["fdic_id"])))
with open(ROOT / "data" / "us-bank-failures.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/us-bank-failures.csv: {len(out)} rows, {out[0]['date']} to {out[-1]['date']}")
