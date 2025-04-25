'''FTSite provides results in Pymol session files. This script extracts predicted binding sites into separate pdb files.'''

import os
import pymol
import sys

pymol.finish_launching()

script_filename = sys.argv[1]
filename = os.path.basename(script_filename)
pymol.cmd.load(script_filename, "mymol")
selection_list = pymol.cmd.get_object_list()
output_directory = os.path.splitext(os.path.basename(script_filename))[0]
os.makedirs(output_directory, exist_ok=True)

for selection_name in selection_list:
    if selection_name.startswith("site_select"):
        pdb_filename = os.path.join(output_directory, f"{selection_name}.pdb")
        pymol.cmd.save(pdb_filename, selection_name)

pymol.cmd.quit()