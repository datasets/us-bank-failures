530 US banks failed in 1989, at the height of the savings and loan crisis; in some recent years none did. Every US bank failure and assistance deal the FDIC lists since 1934 (savings and loans insured by the FSLIC only from 1980), with assets, deposits, estimated cost and acquirer. From the Federal Deposit Insurance Corporation, updated monthly.

## What stands out

- **The savings and loan crisis dwarfs everything else.** 1,969 banks and thrifts failed in 1986-1992, including 530 in 1989 alone. In the 46 years from 1934 to 1979, 558 banks failed in all (the list has no savings and loans before 1980).
- **The financial crisis came next:** 140 failures in 2009 and 157 in 2010. Washington Mutual (2008, $307 billion of assets) is still the largest bank ever to fail.
- **2023 was small in number but huge in size.** Only five banks failed, but they included First Republic ($213 billion) and Silicon Valley Bank ($209 billion), the second- and third-largest failures on record, with estimated losses to the insurance fund of $15 billion and $19 billion.

## Data

### data/us-bank-failures.csv

One row per failed or assisted institution (about 3,500 failures and 600 assistance transactions, April 1934 to the latest failure): name, city and state, date, whether the bank was closed or assisted, the FDIC's resolution code and a plain label, the insurance fund or agency involved, charter class, total assets and deposits, the FDIC's estimated loss and the acquiring bank.

## Caveats

- **Failures and assistance.** Assistance transactions (e.g. support to Citibank in 2008 and Bank of America in 2009) kept banks open; count only `resolution = failure` for failures.
- **Estimated losses** are the FDIC's current estimates, empty for many early failures and where the FDIC has not yet estimated them (Signature Bank, 2023); recent figures change as receiverships wind down.
- **Nominal dollars.** Assets, deposits and losses are not adjusted for inflation; the FDIC reports thousands, converted here to dollars.
- **Savings and loans** that failed before 1989 were insured by the FSLIC and from 1989 to 1995 resolved by the Resolution Trust Corporation. The FDIC's list has FSLIC cases only from 1980, so savings and loans that failed before then are missing and the yearly counts to 1979 cover banks only.

## Source and licence

Source: FDIC BankFind Suite API, bank failures and assistance transactions (https://api.fdic.gov/banks/failures), downloaded 19 December 2026 with `scripts/fetch.sh`.

Licence: public domain, a work of the US federal government. Please credit the FDIC.

## Upkeep

Updated monthly: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the list on the 2nd of each month, rebuilds the CSV and commits it after the data gate passes. Years can pass without a failure.
