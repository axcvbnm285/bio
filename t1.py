from Bio.Seq import Seq

dna_seq = Seq("AGTACACTGGTGATAGATAGGG")

sliced_seq=dna_seq[3:11]
print("Sliced DNA sequence:", sliced_seq)

another_seq=Seq("ATAGTAGATGAT")
concatenated_seq=sliced_seq + another_seq
print("Concatenated DNA sequence:", concatenated_seq)

rna_seq=concatenated_seq.transcribe()
print("rna sequence",rna_seq)

protein_seq=rna_seq.translate()
print("protein sequence",protein_seq)