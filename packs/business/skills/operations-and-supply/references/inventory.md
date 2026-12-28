# Inventory and demand planning

Read before computing stock levels or choosing a forecast method.

## Method by demand pattern

| Pattern | Method |
|---|---|
| Stable | moving average or simple exponential smoothing |
| Trend | Holt |
| Seasonal | Holt-Winters, or decompose (STL) and forecast the remainder |
| Intermittent | Croston or the SBA correction; simulate or bootstrap demand |
| Promoted | clean baseline plus a separate lift layer |
| New item | analog items, stated assumptions, early review |

Tune on a holdout in time order, never on fitting data. Compare with a naive forecast.

## Measures

- WMAPE = sum of absolute errors / sum of actuals. MAPE breaks near zero actuals.
- State the bias sign convention (forecast minus actual here: positive means overstock).
- Tracking signal = cumulative error / mean absolute deviation; a large persistent value means the model drifted.
- History censored by stockouts understates demand: flag or impute before fitting.

## Stock

- Safety stock, demand variation only: `z * sigma_d * sqrt(L + R)` (L lead time, R review period).
- With lead-time variation: `z * sqrt((L + R) * sigma_d**2 + mean_d**2 * sigma_L**2)`, all in the same time unit.
- `z` from a normal table is a **cycle service level** (chance of no stockout per cycle), not fill rate. 95% is 1.645,
  97.5% is 1.96, 99% is 2.33, so 95 to 99% raises safety stock about 41%. Normality fails for lumpy demand.
- Inventory position = on hand + on order - backorders - committed. Reorder on position, never on hand alone.
- EOQ = `sqrt(2 * D * S / H)`; then round to case packs and minimum order quantities and price the excess.

## Traps

- Promotion: forecast the lift, substitutes' cannibalization and the dip afterwards.
- Moving holidays: align on weeks relative to the event.
- Records that disagree with a physical count make every calculation wrong: count first.
- Do not chase a sudden spike that will be over before the lead time.
- ABC by margin, XYZ by variability of de-seasonalized, de-promoted demand.
- Markdown and discontinuation triggers are policy: set them with merchandising.
