'''This script extracts surface residues in a given protein and saves them in separate pdb file.'''

from __future__ import print_function
from pymol import cmd
import sys
import os

def findSurfaceAtoms(selection="all", cutoff=2.5, quiet=1):
    """
    DESCRIPTION
    Finds those atoms on the surface of a protein
    that have at least 'cutoff' exposed A**2 surface area.

    USAGE
    findSurfaceAtoms [ selection, [ cutoff ]]

    SEE ALSO
    findSurfaceResidues
    """
    cutoff, quiet = float(cutoff), int(quiet)

    tmpObj = cmd.get_unused_name("_tmp")
    cmd.create(tmpObj, "(" + selection + ") and polymer", zoom=0)

    cmd.set("dot_solvent", 1, tmpObj)
    cmd.get_area(selection=tmpObj, load_b=1)

    # Threshold on what one considers an "exposed" atom (in A**2):
    cmd.remove(tmpObj + " and b < " + str(cutoff))

    selName = cmd.get_unused_name("exposed_atm_")
    cmd.select(selName, "(" + selection + ") in " + tmpObj)

    cmd.delete(tmpObj)

    if not quiet:
        print("Exposed atoms are selected in: " + selName)

    return selName


def findSurfaceResidues(selection="all", cutoff=2.5, doShow=0, quiet=1):
    """
    DESCRIPTION
    Finds those residues on the surface of a protein
    that have at least 'cutoff' exposed A**2 surface area.

    USAGE
    findSurfaceResidues [ selection, [ cutoff, [ doShow ]]]

    ARGUMENTS
    selection = string: object or selection in which to find exposed
    residues {default: all}

    cutoff = float: cutoff of what is exposed or not {default: 2.5 Ang**2}

    RETURNS
    (list: (chain, resv ) )
        A Python list of residue numbers corresponding
        to those residues w/more exposure than the cutoff.
    """
    cutoff, doShow, quiet = float(cutoff), int(doShow), int(quiet)

    selName = findSurfaceAtoms(selection, cutoff, quiet)

    exposed = []
    cmd.iterate(selName, "exposed.append((chain,resv))", space=locals())

    if not quiet:
        print("Exposed residues:", exposed)

    return exposed

def saveRedResiduesPDB(pdb_file, output_pdb_file, cutoff=2.5):
    cmd.load(pdb_file) 
    exposed_residues = findSurfaceResidues(cutoff=cutoff)
    
    if not exposed_residues:
        print("No exposed residues found with cutoff", cutoff)
        return
    
    exposed_residues_selection = " or ".join([f"chain {chain} and resi {resv}" for chain, resv in exposed_residues])
    cmd.save(output_pdb_file, exposed_residues_selection)


pdb_file = sys.argv[1]
pdb_code = os.path.basename(pdb_file).split('.')[0][0:4]
output_pdb_file = pdb_code + "_exposed_residues.pdb"
saveRedResiduesPDB(pdb_file, output_pdb_file, cutoff=2.5)
