# Snowball → Dzen (ЦИFРА)

Builds `dzenanalytics-import-*-cifra.xlsx` from Snowball portfolio data for account `И_Цифра`.

```bash
python3 tests/test_amort_classification.py
python3 src/cifra_to_dzen.py \
  --template "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx" \
  --out "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07-cifra.xlsx"
```

Bond amortisation (`DRAW` / UI «Амортизация») is mapped to **Инвестиции / Погашение**, separate from coupons.
