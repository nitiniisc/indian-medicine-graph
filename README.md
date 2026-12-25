# Indian medicine graph

Was the medicine you were given the same as the one your doctor prescribed, and is the price very different?

Pick two Indian medicine brands. The page tells you whether the ingredients, strength and form match, draws how the two link through their ingredients, and compares the price per tablet. It also lists every other brand of the same formula, cheapest first.

It is one static page with CSV files. There is no server, account or build step.

> **This is not medical advice.** It compares what is recorded about each pack and can be wrong. Check the composition on the pack, and ask a doctor or pharmacist before switching medicines.

## Run it

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Opening `index.html` directly does not work, because browsers block it from loading the data files.

To host it on GitHub Pages, go to Settings, Pages, choose "Deploy from a branch", then `main` and `/ (root)`.

## Data

| File in `data/` | Contents |
| --- | --- |
| `brands-common.csv`, `brands-more.csv` | Brand, pack price in rupees, and row numbers (from 0) in the company, pack and formula files |
| `formulas.csv` | Ingredients with strengths, form and release type |
| `companies.csv`, `packs.csv` | Company names and pack sizes |
| `price-sources.csv` | Where each dated price comes from, and its date |
| `ingredients.csv` | What common ingredients are for, and which need care when changing brand |
| `side-effects.csv` | Commonly listed side effects, for some formulas |

In graph terms, brands link to a formula and a company, and formulas link to ingredients.

### Sources

- Brands: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) by JuniorAlive (MIT), 253,973 brands.
- Newer prices: 2,618 brands, from price lists that Sun, Alkem, Mankind, Abbott, GSK, Ipca, Alembic, Pfizer (all from 22 September 2025) and Aristo (1 October 2026) publish on their own websites. They carry no open licence; only the brand name, pack and price are used, with a link to each list. See `scripts/updates/prices.csv`.
- Full compositions: 13,804 brands. 13,768 come from the [Medicines Information Dataset (MID)](https://doi.org/10.17632/2vk5khfn6v.3), version 3, published on Mendeley Data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its rows link to Tata 1mg product pages. Only brand names, ingredients and strengths are used, matched and reformatted by `scripts/match_mid.py`. The other 36 come from company leaflets, price lists and product lists, and repeat entries in the brand dataset. See `scripts/updates/compositions.csv`.
- Jan Aushadhi prices: 65 common formulas from [a list dated August 2026](https://sarkariyojana.com/jan-aushadhi-products-medicines-list-with-price-drug-code/).
- `ingredients.csv` was written for this project with AI help and has not been reviewed by a pharmacist.

### Known limits

- Prices without a date are a few years old. Brands were matched to the price lists by name, strength, form and pack size, so a few may be wrong. Some Mankind and Abbott entries give no pack size, and the dataset's pack was assumed. You can type in the price printed on your pack.
- The source names at most two ingredients for most brands. A third was cut off for about 26,700 brands. 13,804 of those have been filled in, and for the other 12,900 or so the page says "Cannot confirm". The cut-off is detected from a trailing space in the source, which was right for about 99.8% of the 7,488 brands with a full formula.
- Ingredients from MID were matched by exact brand name plus the two ingredients and strengths already known, not by company. On 579 brands whose full formula was already known, 564 came out identical. Most of the other 15 differed only in spelling, units or inactive ingredients, but a few were a real mismatch.
- Many vitamins and supplements are missing.
- Prices far from the rest of a formula are marked as possible errors.

## Rebuild the data

Download `DATA/updated_indian_medicine_data.csv` from the source dataset, then:

```sh
python3 scripts/build_brands.py updated_indian_medicine_data.csv scripts/jan-aushadhi.txt data
python3 scripts/build_ingredients.py data
```

`scripts/match_mid.py` refreshes `scripts/updates/compositions.csv` from `MID.xlsx`; run it before `build_brands.py` only if either dataset changes.

To correct a price or composition, edit the files in `scripts/updates/` and rebuild. `id` is the row's id in the source dataset.

## Contributing

Corrections to prices, compositions and Jan Aushadhi entries are welcome. Please include a source, such as the text printed on the pack.

## Licence

MIT, see [LICENSE](LICENSE). The brand data keeps its own notice in [data/LICENSE-Indian-Medicine-Dataset.txt](data/LICENSE-Indian-Medicine-Dataset.txt). Compositions taken from MID remain under CC BY 4.0.
