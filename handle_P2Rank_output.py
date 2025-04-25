'''P2Rank provides results in Pymol session files. This script extracts predicted binding sites into separate pdb files.'''

import os
import pymol
import sys


pymol.finish_launching()

script_filename = sys.argv[1]
filename = str(script_filename)[:4]
pymol.cmd.run(script_filename)

selection_list = pymol.cmd.get_names("selections")
output_directory = filename
os.makedirs(output_directory, exist_ok=True)

for selection_name in selection_list:
    if selection_name.startswith("pocket"):
        pdb_filename = os.path.join(output_directory, f"{selection_name}.pdb")
        pymol.cmd.save(pdb_filename, selection_name)

pymol.cmd.quit()