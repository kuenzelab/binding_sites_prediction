'''ConCavity outputs predicted binding sites in one pdb file. This scripts separates them into separate pdb files.'''

import os
import sys

input_pdb_file = sys.argv[1]
filename = os.path.basename(input_pdb_file)

with open(input_pdb_file, 'r') as pdb_file:
    lines = pdb_file.readlines()
    object_files = {}

    for line in lines:
        if line.startswith(('ATOM', 'HETATM')):
            object_id = int(line[24:29].strip())
            if object_id not in object_files:
                object_files[object_id] = []
            object_files[object_id].append(line)

for object_id, object_lines in object_files.items():
    output_file = filename[:4] + f"_pocket_{object_id}.pdb"
    with open(output_file, 'w') as output_pdb:
        output_pdb.writelines(object_lines)


