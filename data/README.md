# IPL data

## What this project expects

Two CSV files in `data/raw/`:

| File | Contents |
|---|---|
| `matches.csv` | One row per match, from the 2008 season onward |
| `deliveries.csv` | One row per ball. A full history is on the order of 250,000 rows |

That two-file shape is the Kaggle **IPL Complete Dataset** family (match table plus ball-by-ball table). A single-season extract is too small for the season trends and the hypothesis tests.

The raw CSVs are gitignored. Cleaning writes Parquet into `data/processed/`.

## License

Use the license printed on the dataset page you download from. Several Kaggle copies are redistributions of [Cricsheet](https://cricsheet.org/) ball-by-ball data. Keep that attribution with the data, and follow the terms on the copy you actually downloaded (often CC BY-NC-SA). This repository's MIT license covers the code, not the cricket data.

## Download

1. Open the dataset on Kaggle and confirm it contains `matches.csv` and `deliveries.csv` covering 2008 through the latest season.
2. Download the archive.
3. Unzip it so these paths exist:

```
data/raw/matches.csv
data/raw/deliveries.csv
```

If the archive uses a longer filename, rename the files to those two names.

A Kaggle API download also works after you save an API token to `~/.kaggle/kaggle.json`:

```bash
.venv/bin/pip install kaggle
.venv/bin/kaggle datasets download -d <owner>/<dataset-slug> -p data/raw --unzip
```

The slug is the path on the dataset URL (`kaggle.com/datasets/<owner>/<dataset-slug>`). Slugs get renamed as people publish newer seasons, so copy it from the page rather than trusting an old link.
