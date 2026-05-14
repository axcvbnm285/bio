from Bio.Align import PairwiseAligner

# Define sequences
seq1 = "AGTACACTGGT"
seq2 = "AGTAGCTGGT"

# Create aligner
aligner = PairwiseAligner()

# Perform alignment
alignments = aligner.align(seq1, seq2)

# Print best alignment
print(alignments[0])

# Print alignment score
print("Alignment Score:", alignments[0].score)