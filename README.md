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
| `ingredients.csv` | What common ingredients are for, and which need care when changing brand |
| `side-effects.csv` | Commonly listed side effects, for some formulas |

In graph terms, brands link to a formula and a company, and formulas link to ingredients.

### Sources

- Brands: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) by JuniorAlive (MIT), 253,973 brands.
- Jan Aushadhi prices: 65 common formulas from [a list dated August 2026](https://sarkariyojana.com/jan-aushadhi-products-medicines-list-with-price-drug-code/).
- `ingredients.csv` was written for this project with AI help and has not been reviewed by a pharmacist.

### Known limits

- Brand prices are a few years old. You can type in the price printed on your pack.
- The source names at most two ingredients for most brands. Where a third was cut off (about 27,000 brands), the page says "Cannot confirm". The cut-off is detected from a trailing space in the source, which was right for about 99.8% of the 7,488 brands with a full formula.
- Many vitamins and supplements are missing.
- Prices far from the rest of a formula are marked as possible errors.

## Rebuild the data

Download `DATA/updated_indian_medicine_data.csv` from the source dataset, then:

```sh
python3 scripts/build_brands.py updated_indian_medicine_data.csv scripts/jan-aushadhi.txt data
python3 scripts/build_ingredients.py data
```

## Contributing

Corrections to prices, compositions and Jan Aushadhi entries are welcome. Please include a source, such as the text printed on the pack.

## Licence

MIT, see [LICENSE](LICENSE). The brand data keeps its own notice in [data/LICENSE-Indian-Medicine-Dataset.txt](data/LICENSE-Indian-Medicine-Dataset.txt).
