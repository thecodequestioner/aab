# Freshwater withdrawal by sector in Central and South Asia, 2000-2022

Share of each country's total freshwater withdrawal used by agriculture, industry and domestic users, for 13 countries in Central and South Asia.

## Data

- Table: [`water-withdrawal-by-sector.csv`](water-withdrawal-by-sector.csv). Column definitions and types: [`datapackage.json`](datapackage.json).
- Indicators: `ER.H2O.FWAG.ZS` (agriculture), `ER.H2O.FWIN.ZS` (industry) and `ER.H2O.FWDM.ZS` (domestic).
- Coverage: 13 countries, 2000-2022. One row per country, year and indicator. Not every country has every year.
- Missing values are not stored as rows.

## Source

- **Original data:** FAO Global Information System on Water and Agriculture (AQUASTAT).
- **Obtained through:** [`data/sources/aquastat-withdrawal-by-sector`](../../sources/aquastat-withdrawal-by-sector/README.md), via the World Bank World Development Indicators.
- **Licence:** CC BY 4.0. Credit FAO and the World Bank. FAO's Statistical Database Terms of Use also apply, including the restriction on using the data to promote a commercial enterprise.

## Method

- Countries come from the project group `central_and_south_asia` in [`aab/countries.csv`](../../../aab/countries.csv).
- Values are used as published, rounded to two decimals. Nothing is recalculated.

## Coverage

- 13 countries, 2000-2022. Afghanistan, Kazakhstan, Kyrgyz Republic, Tajikistan, Turkmenistan, Uzbekistan, India, Nepal, Pakistan, Sri Lanka, the Maldives, and Bhutan and Bangladesh (from 2008 only) are the countries covered.
- Bangladesh and Bhutan have no values for 2000-2007 in this source. The dataset has no rows for those years.
- One row per country, year and indicator. Missing values are not stored as rows.

## Caveats

- **The three shares do not always add up to 100.** They should, because together they cover all freshwater withdrawal. In this source, the sums range from about 64 to 110 for some country-years. Examples: Maldives in 2005 (about 110) and Turkmenistan in 2019 (about 64). Afghanistan's sums are within 1 point of 100 in every year. Check the sum before using the three shares together.
- Agriculture is mainly irrigation. Its share says how water is used, not how much water is available.
- Latest years can differ between countries. Each value shows its year.
- Values come from AQUASTAT national reporting and may be revised in later releases.

## How to cite

Cite the original source (FAO AQUASTAT, accessed via World Bank WDI), this dataset (version in `dataset.yaml`) and the repository (`CITATION.cff`).
