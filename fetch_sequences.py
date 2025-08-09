from Bio import Entrez, SeqIO

# Set your email (required by NCBI)
Entrez.email = "your email id" #enter mail id 

# List of accession numbers to fetch
accessions = [
    "NC_002023.1",
    "NC_002024.1",
    "NC_002025.1",
    "NC_002026.1",
    "NC_002027.1"
]

output_file = "test_data/small_example.fasta"

with open(output_file, "w") as out_handle:
    for acc in accessions:
        print(f"Fetching {acc}...")
        handle = Entrez.efetch(db="nucleotide", id=acc, rettype="fasta", retmode="text")
        seq_record = SeqIO.read(handle, format="fasta")
        handle.close()
        out_handle.write(seq_record.format("fasta"))

print(f"Saved {len(accessions)} sequences to {output_file}")
