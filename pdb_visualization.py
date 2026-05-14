"""
THEORY:
Theory:
10 a. What is the Protein Data Bank (PDB), and how is it used to access 3D protein structure data?
The Protein Data Bank (PDB) is a repository of 3D structures of proteins, nucleic acids, and other biomolecules.
Used for:
- Studying protein structure.
- Drug design (targeting active sites).
- Structural bioinformatics (predicting 3D structure from sequence).

"""

# Execution Instructions:
# 1. Install dependencies: pip install biopython matplotlib numpy
# 2. Run: python pdb_visualization.py

from Bio.PDB import PDBList, PDBParser
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Download a PDB structure
pdb_id = "1A3N" # Replace with any valid PDB ID
pdb_filename = f"{pdb_id}.pdb"
pdbl = PDBList()

print(f"Downloading PDB structure {pdb_id}...")
try:
    pdbl.retrieve_pdb_file(pdb_id, pdir=".", file_format="pdb")
    
    # Step 2: Parse the PDB file
    parser = PDBParser(QUIET=True)
    # PDBList saves as pdbXXXX.ent
    structure = parser.get_structure(pdb_id, f"pdb{pdb_id.lower()}.ent")
    
    # Step 3: Extract atomic coordinates
    atoms = []
    for model in structure:
        for chain in model:
            for residue in chain:
                for atom in residue:
                    atoms.append(atom.coord)
                    
    atoms = np.array(atoms) # Convert list to NumPy array for easy plotting
    
    # Step 4: Visualize the 3D structure using Matplotlib
    # Using 3D axes
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.scatter(atoms[:, 0], atoms[:, 1], atoms[:, 2], c="blue", marker="o", s=10)
    ax.set_title(f"3D Structure of {pdb_id}")
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.set_zlabel("Z-axis")
    
    print("Saving plot to pdb_structure.png...")
    plt.savefig("pdb_structure.png")
    # plt.show() # Can block execution, so saving to file instead
    
except Exception as e:
    print(f"Error visualizing PDB: {e}")
