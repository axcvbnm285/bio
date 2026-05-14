from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio import SeqIO

# Create a sequence record
record = SeqRecord(
    Seq("ATGCGTACGTAGCTAGCTAG"),
    id="seq1",
    name="Example_Gene",
    description="Example gene sequence",
    annotations={
        "molecule_type": "DNA",
        "gene": "ExampleGene",
        "function": "Hypothetical protein"
    }
)

# Write to GenBank file
SeqIO.write(record, "genbank.gb", "genbank")

# Read and print the file content
with open("genbank.gb", "r") as file:
    print(file.read())