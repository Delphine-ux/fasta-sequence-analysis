
# FASTA Sequence Analysis

## Project Overview
A Python-based bioinformatics project to analyze DNA sequences stored in FASTA format.

The program automatically reads FASTA files and calculates basic sequence properties.

## Features
- FASTA file parsing using Biopython
- Sequence length calculation
- GC content calculation
- Nucleotide composition (A, T, G, C, N)
- CSV report generation

## Tools and Technologies
- Python 3.13
- Biopython 1.86
- CSV module

## Dataset
- Organism: Escherichia coli K-12 MG1655
- Database: NCBI RefSeq
- Accession: NC_000913.3

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Place your FASTA file in the project folder.

Run:

```bash
python sequence_analysis.py sequences.fasta
```

To specify an output filename:

```bash
python sequence_analysis.py sequences.fasta -o report.csv
```

## Output
The program generates a CSV report containing:
- Sequence ID
- Sequence length
- GC content (%)
- Nucleotide counts

## Methodology

GC content is calculated using:

GC Content (%) = ((G + C) / Total Sequence Length) * 100

Nucleotide composition is calculated using Python's Counter function.

FASTA sequences are parsed using Biopython's SeqIO module.

## Author
M.Sc. Bioinformatics
