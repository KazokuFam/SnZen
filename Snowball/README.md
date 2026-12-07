# Snowball → Dzen

Builds Dzen import XLSX from Snowball portfolio data (API cache + CSV). Defaults target **ЦИFРА** / `И_Цифра`.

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
  --skip-amort-check
```

VTBR with Snowball «Начисляется на другой счёт» books **gross** `quantity` (UI «Всего получено») as Дивиденды, keeps НДФЛ from `quantity−profit`, and transfers net `profit` to the external account.

Bond amortisation (`DRAW` / UI «Амортизация») is mapped to **Инвестиции / Погашение**, separate from coupons.
