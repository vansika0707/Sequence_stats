#!/usr/bin/env python3
import argparse
import os
import csv
import matplotlib.pyplot as plt

def parse_fasta(filename):
    """Parse FASTA file into a list of sequences."""
    sequences = []
    with open(filename) as f:
        seq = ""
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if seq:
                    sequences.append(seq)
                    seq = ""
            else:
                seq += line
        if seq:
            sequences.append(seq)
    return sequences

def parse_fastq(filename):
    """Parse FASTQ file into a list of sequences."""
    sequences = []
    with open(filename) as f:
        while True:
            header = f.readline().strip()
            if not header:
                break
            seq = f.readline().strip()
            f.readline()  # skip '+'
            f.readline()  # skip quality
            sequences.append(seq)
    return sequences

def gc_content(seq):
    """Calculate GC content percentage of a sequence."""
    gc_count = seq.count("G") + seq.count("C") + seq.count("g") + seq.count("c")
    return (gc_count / len(seq)) * 100 if len(seq) > 0 else 0

def detect_file_type(filename):
    """Guess file type based on first character of first line."""
    with open(filename) as f:
        first_char = f.readline().strip()[0]
    if first_char == ">":
        return "fasta"
    elif first_char == "@":
        return "fastq"
    else:
        raise ValueError("File format not recognized as FASTA or FASTQ")

def main():
    parser = argparse.ArgumentParser(description="FASTA/FASTQ stats tool")
    parser.add_argument("-i", "--input", required=True, help="Input FASTA or FASTQ file")
    parser.add_argument("-o", "--output", default="results", help="Output directory")
    args = parser.parse_args()

    file_type = detect_file_type(args.input)

    if file_type == "fasta":
        sequences = parse_fasta(args.input)
    else:
        sequences = parse_fastq(args.input)

    lengths = [len(seq) for seq in sequences]
    gc_values = [gc_content(seq) for seq in sequences]

    os.makedirs(args.output, exist_ok=True)

    with open(f"{args.output}/stats.csv", "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["Sequence_ID", "Length", "GC_Content"])
        for i, (length, gc) in enumerate(zip(lengths, gc_values), start=1):
            writer.writerow([f"Seq{i}", length, round(gc, 2)])

    plt.hist(lengths, bins=20, edgecolor="black")
    plt.xlabel("Sequence Length")
    plt.ylabel("Frequency")
    plt.title("Sequence Length Distribution")
    plt.savefig(f"{args.output}/length_histogram.png")
    plt.close()

    print(f"Processed {len(sequences)} sequences from {file_type.upper()} file.")
    print(f"Results saved in '{args.output}/'.")

if __name__ == "__main__":
    main()
