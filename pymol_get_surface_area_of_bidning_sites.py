''' This script calculates the surface area in square Angstroms of the selection (binding site).'''

import __main__
__main__.pymol_argv = ['pymol','-qc']
import pymol
from pymol import cmd, stored
pymol.finish_launching()
import sys
import csv
import os


protein_file = sys.argv[1]
res_file = sys.argv[2]

pdb_code = os.path.basename(protein_file)[:4]


cmd.set('dot_solvent', 1)
cmd.set('dot_density', 3)

cmd.load(protein_file, pdb_code)
cmd.load(res_file, 'residues')  

stored.residues = []
cmd.iterate('residues and chain A', 'stored.residues.append(resi)')
matching_residues = " or ".join([f"(resi {resi} and chain A)" for resi in stored.residues])
cmd.select('my_res', f'{pdb_code} and chain A and ({matching_residues})')

res_area = cmd.get_area('my_res')

csv_file = 'bs_areas.csv'
file_exists = os.path.isfile(csv_file)
with open(csv_file, 'a', newline='') as csvfile:
    writer = csv.writer(csvfile)
    if not file_exists:
        writer.writerow(['PDB Code', 'Area'])
    
    
    writer.writerow([pdb_code, res_area])



