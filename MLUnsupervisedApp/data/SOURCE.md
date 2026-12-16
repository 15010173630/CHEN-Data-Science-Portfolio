# Wholesale Customers sample

- Retrieved on December 7, 2026 from [OpenML dataset 1511, version 1](https://www.openml.org/search?type=data&id=1511).
- [OpenML metadata](https://www.openml.org/api/v1/json/data/1511) and [ARFF download](https://openml.org/data/v1/download/1681131/wholesale-customers.arff).
- Original source: [UCI Wholesale Customers](https://archive.ics.uci.edu/dataset/292/wholesale+customers), provided by Margarida G. M. S. Cardoso.
- Citation requested by OpenML: Abreu, N. (2011). *Analise do perfil do cliente Recheio e desenvolvimento de um sistema promocional*. Mestrado em Marketing, ISCTE-IUL, Lisbon.

## Conversion verified against the original CSV

OpenML uses V1–V7, Channel, Region. V1 duplicates Region; V2–V7 correspond to Fresh, Milk, Grocery, Frozen, Detergents_Paper, Delicassen. The duplicate was removed and the original eight column names restored. All 440 rows and all eight retained values per row were checked against UCI's original CSV in the same row order. No spending values or rows were changed. The spelling Delicassen follows the original CSV.

There are six annual spending variables in monetary units (not a specified currency), and two category codes: Channel and Region. Neither category code is used as a default numeric feature. Channel: 1 = hotel/restaurant/cafe; 2 = retail. Region: 1 = Lisbon, 2 = Porto, 3 = other. These codes describe known categories, not learned clusters.

OpenML metadata labels the licence “Public”; consult the original source for its current reuse terms.
