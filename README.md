# Sequence Statistics
**Sequence Stats** is a simple project that:
1. Fetches DNA/protein sequences from NCBI using their accession numbers via Biopython.
2. Saves the sequences to a FASTA file.
3. Performs sequence statistics such as length calculation and GC content calculation.

The sample data set and the output is saved in the test_data and reullts folders respectively.

## Requirements
- Python 3.8+
- Biopython
- matplotlib

**Create virtual environment** (Optional)
```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
venv\Scripts\activate     # On Windows
```

**To run on the terminal:** 
```bash
python3 sequence_stats.py -i test_data/small_example.fasta -o results
```


## Results
After running the script, the results directory will contain:  

- A **histogram plot** visualizing the distribution of sequence lengths.  
- A **CSV file** summarizing key statistics for each sequence, including sequence length and GC content.  
These files help you quickly assess the characteristics of your input sequences.


## Acknowledgements
- NCBI (National Center for Biotechnology Information) for providing free access to sequence data.
- Biopython community for creating and maintaining the library used in this project.

