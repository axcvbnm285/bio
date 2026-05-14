from Bio import PDB

# Download the PDB file automatically
pdbl = PDB.PDBList()
pdbl.retrieve_pdb_file("1TUP", pdir="pdb", obsolete=False)

# Step 1: Create a PDB parser
parser = PDB.MMCIFParser(QUIET=True)

# Step 2: Fetch a protein structure from the PDB (using a known PDB ID)
pdb_id = "1TUP"
structure = parser.get_structure("protein", "pdb/1tup.cif")

# Step 3: Visualize and manipulate the structure
model = structure[0]  # Get the first model (if there are multiple)
chain = model['A']    # Select chain 'A'

# Step 4: Print out information about the selected chain
print(f"Chain {chain.id}:")
for residue in chain:
    print(residue)

# Step 5: Save the structure for visualization in an external tool
io = PDB.PDBIO()
io.set_structure(structure)
io.save("output.pdb")

