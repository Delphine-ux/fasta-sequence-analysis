
from Bio import SeqIO
from collections import Counter
import csv
import argparse


def analyze_fasta(input_file, output_file):

    results = []

    # Read sequences from FASTA file
    for record in SeqIO.parse(input_file, "fasta"):

        sequence = str(record.seq).upper()
        length = len(sequence)

        if length == 0:
            continue

        # Calculate nucleotide composition
        composition = Counter(sequence)

        # Calculate GC content
        gc_count = composition["G"] + composition["C"]
        gc_content = (gc_count / length) * 100

        # Store sequence information
        row = {
            "Sequence_ID": record.id,
            "Length": length,
            "GC_Content(%)": round(gc_content, 2),
            "A_Count": composition["A"],
            "T_Count": composition["T"],
            "G_Count": composition["G"],
            "C_Count": composition["C"],
            "N_Count": composition["N"]
        }

        results.append(row)

    if not results:
        raise ValueError("No non-empty FASTA sequences found.")

    # Write results to CSV
    with open(output_file, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("Analysis completed successfully!")
    print("Total sequences analyzed:", len(results))
    print("Output saved to:", output_file)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="FASTA Sequence Analysis"
    )

    parser.add_argument(
        "input",
        help="Input FASTA file"
    )

    parser.add_argument(
        "-o",
        "--output",
        default="sequence_report.csv",
        help="Output CSV file"
    )

    args = parser.parse_args()

    analyze_fasta(args.input, args.output)
