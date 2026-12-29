# gget

Read before installing or running `gget`. The three commands below ran on v0.30.9 (December 2026). Check the
current documentation at pachterlab.github.io/gget and the release notes.

## Setup

- Python 3.12 or newer (since v0.30.7). Install in an isolated environment, with the user's authorization.
- `gget search` needs a one-time extra: `gget setup search` or `pip install "gget[search]"`. It adds a GPL-licensed
  MySQL connector, so check licence policy before adding it to a product.
- `gget setup` also covers `alphafold` (about 4 GB of parameters), `cellxgene`, `elm`, `cbio`, `gpt`.
- `alphafold` and `gpt` are deprecated and not actively maintained.

## Modules

`search` (find Ensembl IDs), `info`, `seq`, `ref`, `blast`, `blat`, `muscle`, `diamond`, `pdb`, `enrichr`,
`opentargets`, `archs4`, `bgee`, `cbio`, `cosmic`.

```bash
gget search -s human -l 10 -o brca1-search.json brca1
gget info ENSG00000012048 -o brca1-info.json
gget seq ENSG00000012048 -o brca1.fa
```

`search` needs the extra above; without it the command fails with an `ImportError`. Table modules print JSON unless
`-csv`, and `seq` writes FASTA. In Python, `info` returns a data frame and `seq` a list of FASTA lines.

## Changes that alter results

- v0.30.9: transcript sequences from `gget seq` are spliced cDNA, not the genomic span; results from older versions
  differ. `opentargets` returns results up to `limit`.
- v0.30.8 changed `opentargets` expression columns; v0.30.5 rewrote `opentargets` and removed `--filter_mode`.

## Licences and disclosure

- `gget blast` sends the sequence to a remote BLAST service (default 50 hits, `-l` to cap). Not for unpublished or
  patient-derived sequences without permission.
- COSMIC needs an account and a database download (hundreds of MB to GB); commercial use carries licence fees. Do not
  pass the password as a flag or keep it in a script.

## Log

Date, `gget --version`, module, arguments, species and assembly, Ensembl release, output file, setup extras. Pin the
release with `-r` when the result must be reproducible.

Not for regulated clinical interpretation or high-volume pipelines: use pinned local databases and dedicated tools.
