from Bio import Entrez, SeqIO

# Step 1: Always provide your email (required by NCBI)
Entrez.email = "your_email@example.com"   # 🔴 replace with your email

# Step 2: Fetch sequence from NCBI database
handle = Entrez.efetch(
    db="nucleotide",
    id="NM_001301717",
    rettype="gb",
    retmode="text"
)

# Step 3: Read GenBank record
record = SeqIO.read(handle, "genbank")
handle.close()

# Step 4: Print details
print("Accession Number:", record.id)
print("Description:", record.description)
print("Organism:", record.annotations["organism"])
print("Sequence:", record.seq)
print("Length:", len(record.seq))
print("Features:", record.features)