# Snowball → Dzen

Builds Dzen import XLSX from Snowball portfolio data (API cache + CSV). Defaults target **ЦИFРА** / `И_Цифра`.

**Account map (update on each new xlsx):** [docs/snowball-dzen-account-map.md](docs/snowball-dzen-account-map.md)

**Counterparty → tags (Инвестиции comments):** [docs/snowball-dzen-counterparty-tags.md](docs/snowball-dzen-counterparty-tags.md)

```bash
python3 tests/test_amort_classification.py
python3 tests/test_counterparty_mapping.py
python3 src/cifra_to_dzen.py \
  --template "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx" \
  --out "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07-cifra.xlsx"
```

ВТБ_13GBZB (БС) example (account from Dzen Справочники; CSV synthesized from MCP when no official export on NAS):

```bash
python3 src/cifra_to_dzen.py \
  --template "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx" \
  --out "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07-vtb-13gbzb.xlsx" \
  --csv "/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_ВТБ_13GBZB_(БС)_2026-12-08.csv" \
  --api-cache "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-vtb-13gbzb" \
  --holdings "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-vtb-13gbzb/holdings.txt" \
  --account "И_ VTB _13GBZB (БС)" \
  --external-cash "VTB" \
  --cash-payee "" \
  --dividend-external VTBR=VTB_2987 \
  --dividend-external SU26229RMFS3=VTB_2987 \
  --skip-amort-check
```

Snowball «Начисляется на другой счёт» (dividends **or** coupons): book **gross** `quantity` (UI «Всего получено») as Дивиденды/Купоны, keep НДФЛ from `quantity−profit`, transfer net `profit` to the external account (`--dividend-external TICKER=Account`). Use `--auto-dividend-external Account` to infer tickers from portfolio `cashBalance` vs API cash recon (no-op when cash already matches).

ВТБ_ 143Y8Q (ИИС) example:

```bash
python3 src/cifra_to_dzen.py \
  --template "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx" \
  --out "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-09-vtb-143y8q-iis.xlsx" \
  --csv "/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_ВТБ_143Y8Q_(ИИС)_2026-12-09.csv" \
  --api-cache "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-vtb-143y8q-iis" \
  --holdings "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-vtb-143y8q-iis/holdings.txt" \
  --account "И_VTB_143Y8Q (ИИС)" \
  --external-cash "VTB" \
  --cash-payee "" \
  --auto-dividend-external VTB_2987 \
  --skip-amort-check
```

## Zenmoney ↔ Snowball reconcile

**Snowball is the source of truth.** Diffs mean adjust Zenmoney/Dzen (or note aggregates/date shifts), not rewrite Snowball.

Zenmoney MCP needs OAuth; use a Dzen analytics backup + Snowball API cache:

```bash
python3 src/reconcile_zenmoney_snowball.py \
  --dzen-backup "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-backup-2026-12-07_23-29-54.json.gz" \
  --api-cache "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-vtb-13gbzb" \
  --account "И_ VTB _13GBZB (БС)" \
  --dividend-external VTBR \
  --dividend-external SU26229RMFS3 \
  --snowball-cash 49.54
```

Matches on `(date, amount, type family)`. Prints unmatched ops and buy `price×qty` vs `totalAmount−fee` gaps (the **3.12** asset class).

Bond amortisation (`DRAW` / UI «Амортизация») is mapped to **Инвестиции / Погашение**, separate from coupons.
