# CS2 Major showmatch: commercial analytics & financial modelling
**Tools:** Python · Excel · Matplotlib · CSV · Git

**Skills:** Business Analytics · Financial Modeling · Market Research · Data Validation · Sensitivity Analysis · KPI Development

**Independent portfolio case | Research snapshot: 4 December 2026**

## Business question
Can CS2 Major showmatches generate measurable commercial value through sponsorship and fan engagement?

## Results
- Three historical Majors and three showmatches are documented. The largest event-wide peak in the sample was Cologne (2.751 million). Event-wide audience is not showmatch reach.
- The Budapest official VOD shows a branded showmatch; other partner examples demonstrate event-wide inventory, not commercial ROI.
- No isolated live showmatch audience or sponsor contract value was established. Missing audience cells stay blank.
- The illustrative base model produces $65,000 revenue, $42,900 costs and $22,100 contribution before tax/overhead (34%). With $5,000 other revenue assumed, the break-even sponsor fee is $37,900 and the fee for a 20% margin is $48,625. These are scenario calculations, not real commercial outcomes.
- Recommendation: test a rights-cleared, free, non-transferable off-platform reward with one sponsor and one showmatch, conditional on organizer inventory, supplier quotes, approvals and segment measurement.

## Deliverables
- [Excel model and dashboard](financial_model/CS2_Showmatch_Final_Model.xlsx): 16 worksheets, 3 scenarios, sensitivity matrix, source register and formula checks.
- [Business case](documentation/BUSINESS_CASE.md): findings, decision, proposed pilot, KPIs and limitations.
- [Source register](sources/source_register.csv): 28 source entries, including re-check method and limitations. Some were reviewed through indexed excerpts or only partially accessed.
- `data/processed/`: normalized tournament, match, roster and sponsor evidence tables.
- `analysis/`: reproducible Python model and validation; `tests/`: automated tests.
- `financial_model/`: assumptions, formulas and generated scenario/sensitivity outputs.
- `deliverables/`: revised longer-form original materials and presentation.

![Tournament audience benchmark](charts/tournament_peak_viewers.png)

## Reproduce locally
```bash
python -m pip install -r requirements.txt
python analysis/analyze_case.py
python -m unittest discover -s tests -v
```
The model and data checks run using the Python standard library; matplotlib is only needed for the chart. The script does not fetch live data. The CSVs are a manually curated historical snapshot. Changes to Excel inputs do not automatically update the baseline CSV; edit the CSV separately to reproduce modified scenarios in Python.

## Research Scope & Limitations
This independent case study evaluates the commercial potential of CS2 Major showmatches using publicly available data and scenario-based financial modeling.

Financial projections are illustrative estimates rather than actual commercial results. Data sources, assumptions, and limitations are documented in the methodology and source register.
