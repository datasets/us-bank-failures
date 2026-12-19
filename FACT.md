# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/us-bank-failures.csv')))
f=collections.Counter(int(x['year']) for x in r if x['resolution']=='failure')
print(f[1989], sum(f[y] for y in range(1986,1993)), sum(v for k,v in f.items() if k<1980), f[2009], f[2010], f[2023], f[2026], [y for y in range(1934,2027) if not f[y]])
print(sorted(((int(x['total_assets_usd'] or 0), x['name'], x['year'], x['resolution']) for x in r), reverse=True)[:6])
print([(x['name'], x['estimated_loss_usd']) for x in r if x['year']=='2023'])
print(len(r), sum(x['resolution']=='failure' for x in r))
PY
```

Expected: 1989 530; 1986-1992 1,969; 1934-1979 558; 2009 140; 2010 157; 2023 5; 2026 7; zero years 2005, 2006, 2018, 2021, 2022. Largest by assets: Bank of America and Citibank (assistance), then Washington Mutual $307bn (2008, failure), First Republic $213bn, SVB $209bn. Losses: SVB $18.6bn, First Republic $15.2bn (Signature pending, blank). 4,120 rows, 3,527 failures.
