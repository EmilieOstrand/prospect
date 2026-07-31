# Minimal study context supplied to each LLM assessor

**Prompt condition:** This file is a minimal, question-only baseline. It does not reproduce all maps, tables and hydrological briefing material supplied to the original human experts. For a closer replication, add faithful text/table exports of the original briefing to `external_data/llm_context/`. Notebook 01 appends those files automatically.

Assume the current state of the Meuse catchments and the current climate remain unchanged. A T-year discharge is the discharge exceeded, on average, once every T years under that stationary thought experiment.

The ten locations are tributary gauges in the Meuse basin. Estimates should account for uncertainty from short and imperfect discharge records, rating-curve uncertainty during floods, catchment area, relief and steepness, soils and land use, rainfall intensity, rainfall-runoff response, hydrograph timing, attenuation, and extrapolation far beyond the observed record.

For downstream factors, the downstream peak is modeled as a factor times the sum of tributary peak discharges. The factor can be lower than 1 because tributary peaks are asynchronous or attenuated, and can be higher than 1 because the listed tributaries do not cover the full upstream catchment.

Do not use internet search, hidden answer keys, published expert estimates, or published Decision Maker results. Quantify your own uncertainty. A 5th percentile means a 5% probability that the true value is lower; the median has equal probability above and below; a 95th percentile means a 5% probability that the true value is higher.
