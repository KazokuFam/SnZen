# Report format: Snowball ↔ Dzen export/load

**Required in every export and load report** (preference 2026-12-09).

Snowball is the source of truth. Always show:

1. **Header meta** — portfolio, Dzen account, SoT path, ops counts, merchants created, posted/skipped/errors (load).
2. **Summary by type** — table exactly:

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | … | … | … |
| Актив (покупка) | … | … | … |
| Комиссия | … | … | … |
| Дивиденды | … | … | … |
| Купоны | … | … | … |
| Погашение | … | … | … |
| НДФЛ | … | … | … |
| Перевод | … | … | … |
| **Σ** | … | … | … |

Δ = Dzen − Snowball. Mark material nonzero Δ with a short note under the table.

3. **Asset-level table** — per ticker/ISIN (qty from Snowball holdings when known):

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|

Cell format: `Snow/Dzen/Δ` or `—` if both zero.

4. **Gaps** — list Dzen-only / Snowball-only ops that drive nonzero Δ (id/date/amount/comment).
5. **Merchant** — existing only; never create; ticker/ISIN match.

Filled amount reports are not kept in git; write them only when Margo asks for a run report.
