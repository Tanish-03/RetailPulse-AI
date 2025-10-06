import csv, random, uuid, os, datetime
from datetime import timezone

def generate_pos_csv(path, n_rows=100, date_str=None, store_id="S01", currency="INR"):
    date = datetime.date.today() if date_str is None else datetime.date.fromisoformat(date_str)
    header = [
        "transaction_id","transaction_ts","store_id","product_id",
        "qty","unit_price","currency","payment_type",
    ]
    payment_types = ["CASH", "CARD", "UPI", "WALLET"]
    product_ids = [f"P{100+i}" for i in range(50)]
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header)
        for _ in range(n_rows):
            tid = str(uuid.uuid4())
            t = (datetime.datetime.combine(date, datetime.time.min, tzinfo=timezone.utc)
                 + datetime.timedelta(seconds=random.randint(0, 86399)))
            w.writerow([
                tid, t.isoformat().replace("+00:00","Z"), store_id,
                random.choice(product_ids), random.randint(1,5),
                round(random.uniform(50, 999), 2), currency, random.choice(payment_types)
            ])

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--date", default=None, help="YYYY-MM-DD")
    p.add_argument("--rows", type=int, default=200)
    p.add_argument("--store", default="S01")
    p.add_argument("--outdir", default="data/landing")
    a = p.parse_args()

    fname = f"pos_daily_{(a.date or datetime.date.today().isoformat())}.csv"
    out_path = os.path.join(a.outdir, fname)
    generate_pos_csv(out_path, n_rows=a.rows, date_str=a.date, store_id=a.store)
    print(f"Wrote {fname} in {a.outdir}")
