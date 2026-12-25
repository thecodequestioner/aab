# FAO AQUASTAT: freshwater withdrawals by sector, via the World Bank WDI

Share of each country's total freshwater withdrawal used by agriculture, industry and domestic users, for the Central and South Asia group, 2000-2022.

## Obtaining the data

Automatic. The pipeline downloads these World Bank indicators for the countries in `source.yaml`, and logs each download in `RETRIEVAL_LOG.csv`. Run `python -m aab build --refresh` to download again.

| Indicator code | Name |
|---|---|
| `ER.H2O.FWAG.ZS` | Annual freshwater withdrawals, agriculture (% of total freshwater withdrawal) |
| `ER.H2O.FWIN.ZS` | Annual freshwater withdrawals, industry (% of total freshwater withdrawal) |
| `ER.H2O.FWDM.ZS` | Annual freshwater withdrawals, domestic (% of total freshwater withdrawal) |

## Definitions

- **Freshwater withdrawal:** water taken from rivers, lakes and groundwater for use, as a share of the country's total withdrawal.
- The three sectors are agriculture (mainly irrigation), industry, and domestic (municipal) use.

## Licence and credit

- Original: FAO Global Information System on Water and Agriculture (AQUASTAT). https://data.apps.fao.org/aquastat/
- Distributed by: World Bank World Development Indicators. https://data.worldbank.org/indicator/ER.H2O.FWAG.ZS
- Licence: CC BY 4.0, as stated on the World Bank page. Credit FAO and the World Bank.
- FAO's Statistical Database Terms of Use also apply, including the restriction on using the data to promote a commercial enterprise. https://www.fao.org/contact-us/terms/db-terms-of-use/en/

## Known gaps

- Afghanistan's series runs from 1987 to 2022 in WDI. Other countries may have gaps or later years.
- Values are sourced from AQUASTAT national reporting and may be revised in later releases.
