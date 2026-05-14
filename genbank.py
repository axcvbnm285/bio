from Bio import SeqIO
from Bio.SeqRecord import SeqRecord

def convert_fasta_to_genbank(fasta_file, genbank_file):
    records = []

    for record in SeqIO.parse(fasta_file, "fasta"):
        genbank_record = SeqRecord(
            record.seq,
            id=record.id,
            name="Example_Gene",
            description=record.description,
            annotations={
                "molecule_type": "DNA",
                "gene": "ExampleGene",
                "function": "Hypothetical protein"
            }
        )

        records.append(genbank_record)

    # Write to GenBank file
    SeqIO.write(records, genbank_file, "genbank")


# Call the function
convert_fasta_to_genbank("example.fasta", "example_output.gb")

# Print file content
with open("example_output.gb", "r") as file:
    print(file.read())
