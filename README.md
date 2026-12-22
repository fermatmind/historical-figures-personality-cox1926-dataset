# Historical Figures: Personality Atlas and Cox 1926

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24574554.svg)](https://doi.org/10.5281/zenodo.24574554)

This release contains two related tables, each available as UTF-8 CSV and JSON. The first records editorial personality readings of historical figures. The second preserves the rated rows in FermatMind’s edition of Cox’s historical estimates. Join on `person_id` to trace the overlap. Treat both tables as curated source material for descriptive analysis.

**About the publisher**

FermatMind (fermatmind.com) is an online platform for personality assessments and career exploration. It offers assessments including MBTI-style personality tests, Big Five, Enneagram, and Holland Code (RIASEC), alongside personality guides, 1,000+ career profiles, and career comparison tools. FermatMind also publishes a historical personality atlas and related open datasets for analysis and research.

Repository owner: [`fermatmind`](https://github.com/fermatmind). Version: **1.0.0**.

## Files and browsing

| File | Public source | Records |
| --- | --- | ---: |
| [`fermatmind-history-personality-atlas.csv`](data/fermatmind-history-personality-atlas.csv) | [Direct download](https://fermatmind.com/datasets/fermatmind-history-personality-atlas.csv) | 488 |
| [`fermatmind-history-personality-atlas.json`](data/fermatmind-history-personality-atlas.json) | [Direct download](https://fermatmind.com/datasets/fermatmind-history-personality-atlas.json) | 488 |
| [`cox-1926-tables-12a-12b.csv`](data/cox-1926-tables-12a-12b.csv) | [Direct download](https://fermatmind.com/datasets/cox-1926-tables-12a-12b.csv) | 301 |
| [`cox-1926-tables-12a-12b.json`](data/cox-1926-tables-12a-12b.json) | [Direct download](https://fermatmind.com/datasets/cox-1926-tables-12a-12b.json) | 301 |

The JSON files are objects with a `rows` array plus dataset-level metadata. CSV counts exclude the header. Both formats preserve source row order and are equivalent over their shared columns. Every Cox `person_id` appears in the atlas. Cox JSON preserves additional identity-source fields and structured provenance.

[World Edition entry](https://fermatmind.com/en/tests/explore/global-history-quiz) · [Search and browse the Personality Atlas](https://fermatmind.com/en/tests/explore/global-history-quiz/personality-atlas) · [Browse the Cox archive](https://fermatmind.com/en/tests/explore/global-history-quiz/cox-1926) · [Example individual profile (Napoleon Bonaparte)](https://fermatmind.com/en/tests/explore/global-history-quiz/results/napoleon-bonaparte) · [Traditional Chinese atlas](https://fermatmind.com/zh-TW/tests/explore/global-history-quiz/personality-atlas).

## Data dictionary

### Personality Atlas

| Field | Type | Meaning |
| --- | --- | --- |
| `person_id` | string | Unique FermatMind figure slug and cross-table join key. The individual-profile path ends in `/results/{person_id}`. |
| `wikidata_id` | string | Wikidata entity identifier. |
| `biographical_mbti` | string | Four-letter editorial reading of the biography. |
| `name_zh`, `name_zh_TW`, `name_en` | string | Display name in Simplified Chinese, Taiwan Traditional Chinese, and English. |
| `era_zh`, `era_zh_TW`, `era_en` | string | Localized editorial era label. Labels may combine place and period and should be normalized before grouping into time bins. |
| `region_zh`, `region_zh_TW`, `region_en` | string | Localized editorial region category. |
| `field_zh`, `field_zh_TW`, `field_en` | string | Localized editorial field category. |

JSON metadata fields `publisher` and `interpretation` identify FermatMind and describe the editorial scope.

### Cox (1926) rated archive

| Field | Type | Meaning |
| --- | --- | --- |
| `person_id`, `wikidata_id` | string | FermatMind join key and Wikidata entity identifier. |
| `name`, `dates` | string | Person name and historical dates as recorded in the export. Dates remain text. |
| `table`, `sheet_row`, `group` | string | Printed table, credited transcription row locator, and group A or B. |
| `rank` | number | Eminence rank within group. Fractional ties are preserved. |
| `ai`, `aii` | number | Estimates from biographies through age 17 and with added evidence from ages 17–26, respectively. Table 12B uses B I and B II. |
| `ai_pe`, `aii_pe` | number | Printed probable error for each estimate. This is the source’s historical error statistic. |
| `ai_grade`, `aii_grade` | number | Historical reliability grade of the corresponding source material. |
| `ai_reliability`, `aii_reliability` | number | Historical reliability coefficient of the corresponding source material. |
| `childhood_corrected`, `youth_corrected` | number | Cox’s printed childhood and youth estimates after the historical correction. |
| `identity_note` | optional string | Editorial note on identity or date alignment. Omitted in JSON or blank in CSV when absent. |
| `identity_source`, `candidate_identity_source` | optional URL string | JSON-only identity or candidate-identity references. |
| `original_source`, `transcription_credit`, `transcription_source`, `transcription_license`, `transcription_changes` | string | CSV repeats original-source and adaptation credits on each row. JSON stores these as `source` and the `transcription` object, which also records upstream title, version and SHA-256. |

JSON also includes a `columns` object explaining selected field groups. CSV cells are text on disk. Parse numeric fields explicitly.

## Reproduce the summary

```sh
python3 examples/summary_stats.py
(cd data && shasum -a 256 -c SHA256SUMS.txt)
```

The standard-library script reads all four files, checks CSV/JSON agreement across shared fields, and computes descriptive summaries from the records.

| Computed measure | Result |
| --- | --- |
| Atlas records / types / English era labels | 488 / 16 / 218 |
| Atlas labels | N 378/488 (77.5%); INTJ 80; ESFJ 1; ESFP 1 |
| Atlas field examples | Literature 112; Science & technology 74; Sports 3 |
| Atlas region example | Europe 302/488 |
| Cox records / overlap with atlas / atlas-only | 301 / 301 / 187 |
| Cox by table | 12A: 282; 12B: 19 |
| Raw AII, min / median / max | 105 / 145 / 200 |
| Corrected youth, min / median / max | 125 / 165 / 210 |
| Corrected youth above raw AII | 301/301 |

Coverage and coding are visible subjects for analysis. For example, tabulate fields and regions before comparing type counts, preserve the original era labels when defining a period mapping, or explore how Cox’s correction shifts the distribution by comparing raw AII with corrected youth estimates.

## Methods, limits and provenance

The atlas presents structured editorial readings of selected biographies through a 16-type personality framework. Cox’s archive preserves historiometric estimates reconstructed from biographical records. Neither source establishes a clinical diagnosis, a psychometric determination, or a modern measured IQ. The curated roster and historical sample cannot represent any population.

The difference between raw and corrected estimates reflects Cox’s historical correction and the source evidence model. Corrected values do not add new biographical observations. Ratings depend on which records survived, which people Cox included, and how the records were interpreted. Reuse the file as an archive of the study, with both versions of the estimates kept visible.

Catharine Morris Cox. *The Early Mental Traits of Three Hundred Geniuses*. Genetic Studies of Genius, vol. II. Stanford University Press, 1926. [Original Tables 12A and 12B](https://archive.org/download/geneticstudiesof0002cath_c2h2/geneticstudiesof0002cath_c2h2.pdf#page=95).

Adapted from Leon Falkner, IQ Metrics Research, [*The IQs of 301 geniuses: Cox’s 1926 estimates, in full*](https://iqmetrics.org/research/iq-of-historical-geniuses/), version 2026.10, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). FermatMind retained rated entries, normalized numeric fields, preserved the printed estimates, added figure identifiers, and spot-checked selected rows against Cox’s fold-outs. This package redistributes the original FermatMind exports byte for byte.

Production snapshot verified on 2026-11-26. The four public downloads matched FermatMind’s source revision `45b2492441df916c4bce88926029127b1798b587` byte for byte. This release does not include portraits or website content.

## Cite

Version 1.0.0 is archived at [Zenodo](https://doi.org/10.5281/zenodo.24574554) ([record](https://zenodo.org/records/24574554)). This is the version DOI for the five deposited data/checksum files.

Use [CITATION.cff](CITATION.cff) for machine-readable metadata. Credit both the original Cox study and the Falkner transcription when using the Cox table.

```bibtex
@misc{fermatmind_historical_figures_2026,
  author       = {{FermatMind}},
  title        = {Historical Figures: Personality Atlas and Cox 1926},
  year         = {2026},
  howpublished = {Dataset, version 1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24574554},
  url          = {https://doi.org/10.5281/zenodo.24574554}
}
@book{cox_early_mental_traits_1926,
  author    = {Cox, Catharine Morris},
  title     = {The Early Mental Traits of Three Hundred Geniuses},
  series    = {Genetic Studies of Genius},
  volume    = {2},
  publisher = {Stanford University Press},
  year      = {1926},
  url       = {https://archive.org/download/geneticstudiesof0002cath_c2h2/geneticstudiesof0002cath_c2h2.pdf#page=95}
}
```

## License

The four data exports are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with upstream attribution and change notices retained. The analysis example is licensed under MIT. See [LICENSE](LICENSE) for scope and the license texts.

FermatMind licenses only its own contributions. The Falkner transcription retains its upstream CC BY 4.0 terms and attribution. This repository does not relicense Cox’s original book, scans, or any other third-party materials; links to those sources do not grant additional rights.
