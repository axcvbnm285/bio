from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio.SeqFeature import SeqFeature, FeatureLocation

# Create SeqRecord
record = SeqRecord(
    Seq("ATGCGTACGTAGCTAGCTAG"),
    id="seq1",
    name="Example_Gene",
    description="An example DNA sequence for gene annotation.",
    annotations={"molecule_type": "DNA"}  # Required
)

# Add annotations
record.annotations["gene"] = "ExampleGene"
record.annotations["function"] = "Hypothetical protein"
record.annotations["organism"] = "Synthetic organism"

# Add feature (gene location)
feature = SeqFeature(
    FeatureLocation(0, 20),  # correct length
    type="gene",
    qualifiers={"gene": "ExampleGene"}
)

record.features.append(feature)

# Print details
print("ID:", record.id)
print("Name:", record.name)
print("Description:", record.description)
print("Annotations:", record.annotations)
print("Features:", record.features)
