from Bio import Phylo, AlignIO
from Bio.Phylo.TreeConstruction import DistanceTreeConstructor, DistanceCalculator
import matplotlib.pyplot as plt
import io

# Step 1: Create alignment data in Clustal format
clustal_data = """CLUSTAL W multiple sequence alignment

seq1    ATGCGTACGTA
seq2    ATGCGCTAGCT
seq3    ATGCGCTAGAC
"""

# Step 2: Load alignment
alignment = AlignIO.read(io.StringIO(clustal_data), "clustal")

# Step 3: Calculate distance matrix
calculator = DistanceCalculator("identity")
distance_matrix = calculator.get_distance(alignment)

# Step 4: Construct phylogenetic tree using UPGMA
constructor = DistanceTreeConstructor()
tree = constructor.upgma(distance_matrix)

# Step 5: Display tree in text format
print("\nPhylogenetic Tree (ASCII Format):\n")
Phylo.draw_ascii(tree)

# Step 6: Visualize tree graphically
fig = plt.figure(figsize=(8, 5))
ax = fig.add_subplot(1, 1, 1)

# Draw tree with branch labels
Phylo.draw(
    tree,
    axes=ax,
    do_show=False
)

# Title
plt.title("Phylogenetic Tree")

# Display plot
plt.show()