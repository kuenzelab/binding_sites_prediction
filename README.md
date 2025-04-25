Collection of scripts to perform benchmarking of binding site prediction methods.

A) Handle of pdb files.
	1. extract_binding_site_residues_from_pdb_into_csv.py
		Extracts residues 4.0 Angstroms away from the bound ligand in a csv file.

		for every protein_pdb in directory;
		do
		python3 extract_binding_site_residues_from_pdb_into_csv.py  protein_pdb ligand_pdb
		
	2. extract_binding_site_residues_from_pdb_into_separate_pdb.py
		Extracts residues 4.0 Angstroms away from the bound ligand in a separate pdb file.

		for every protein_pdb in directory;
		do
		python3 extract_binding_site_residues_from_pdb_into_separate_pdb.py protein_pdb ligand_pdb

	3. extract_ligand_from_pdb.py
		Extracts ligand from protein pdb file.

		for every complex.pdb (protein+ligand) in directory;
		do
		python3 extract_ligand_from_pdb.py complex.pdb

	4. calculate_ligand_properties_with_rdkit.py
		Calculates ligand properties with RDKit by by specifying paths to ligands’ and output directories.

	5. calculate_average_values_of_ligand_properties_across_dataset.py
		Averages ligand properties values across dataset by specifying ligand properties file obtained from calculate_ligand_properties_with_rdkit.py.

	6. calculate_distance_between_membrane_center_and_ligand_binding_site.py
		Calculates distance between the membrane center and the ligand binding site by specifying protein file from the OPM database and ligand name within the script.

	7. calculate_percentage_ratio_of_individual_residues.py
		Calculates percentage ratio of each individual amino acid in a given protein for each protein chain by taking csv file with binding site residues from extract_binding_site_residues_from_pdb_into_csv.py.

	8. reshape_data_with_residues_percentage_ratios.py
		Reshapes dataframe obtained from calculate_percentage_ratio_of_individual_residues.py with percentage ratios for each amino acid residue.

	9. combine_percentage_ratios_of_individual_residues_across_protein_dataset.py
		Combines amino acid percentage ratios obtained from reshape_data_with_residues_percentage_ratios.py for every protein in the dataset in one file.

	10. findSurfaceResidues_from_pymol.py
		Extracts surface residues in a given protein and saves them in a separate pdb file.

		for every protein_pdb in directory;
		do
		python3 findSurfaceResidues_from_pymol.py protein_pdb

	11. submit_proteins_to_consurf_with_output_saving.py
		Submits protein pdb to Consurf website and saves the output pdb with residues conservation scores as b factors on a local machine.

	12. extract_conservation_scores_from_pdb.py
		Extracts Consurf scores for every surface residue (binding + nonbinding surface residues).

		for every Consurf_output pdb file in directory;
		do 
		python3 extract_conservation_scores_from_pdb.py Consurf_output surface_residues_pdb (from findSurfaceResidues_from_pymol.py) binding_site_residues_pdb (from extract_binding_site_residues_from_pdb_into_separate_pdb.py)

	13. extract_membrane_embedded_protein_part_from _opm_database.py
		Extracts membrane-embedded part of the given protein from the OPM database and saves the output pdb.

		for every opm_output_pdb file in directory;
		do 
		python3 extract_membrane_embedded_protein_part_from _opm_database.py opm_output_pdb

	14. align_ membrane_embedded_protein_part_from _opm_with_cleaned_protein.py
		Aligns membrane embedded protein part from the OPM database with the cleaned protein used in this study and saves the output pdb.

		for every protein_pdb file in directory;
		do
		python3 align_ membrane_embedded_protein_part_from _opm_with_cleaned_protein.py protein_pdb output_pdb (from extract_membrane_embedded_protein_part_from _opm_database.py)

	15. pymol_get_surface_area_of_bidning_sites.py
		Calculates the surface area in square Angstroms of the selection (binding site).

		for every protein_pdb file in directory;
		do
		python3 pymol_get_surface_area_of_bidning_sites.py protein_pdb binding_residues_pdb (from extract_binding_site_residues_from_pdb_into_separate_pdb.py)

B) Handle of methods' outputs.
	1. handle_FTSite_output.py
		FTSite provides results in Pymol session files. This script extracts predicted binding sites into separate pdb files.

		for every pymol_session in directory;
		do
		python3 handle_FTSite_output.py pymol_session

	2. renumber_residues_from_GRaSP_output.py
		GRaSP provides results in csv files. This script renumbers residues to comply with the cleaned protein with the actual binding site.

		for every grasp_csv in directory;
		do
		python3 renumber_residues_from_GRaSP_output.py grasp_csv

	3. handle_GRaSP_output.py
		This script extracts binding sites residues from the GRaSP csv output (from  renumber_residues_from_GRaSP_output.py) and combines them in one pdb file.

		for every csv in directory;
		do
		python3 handle_GRaSP_output.py
	
	4. postgrasp_clustering.py
		This script performs DBSCAN clustering of GRaSP predictions (positive residues) and outputs clusters and noise residues as individual pdb files.
		
		for evert csv in directory;
		do
		python3 postgrasp_clustering.py
		
	5. plb_calculation.py
		This script calculates the propensity for ligand binding (PLB index) for every cluster obtained in post-GRaSP DBSCAN clustering and reranks them 			accordingly.
		
		for every cluster pdb;
		do
		python3 plb_calculation.py

	6. handle_P2Rank_output.py
		P2Rank provides results in Pymol session files. This script extracts predicted binding sites into separate pdb files.

		for every pymol_session in directory;
		do
		python3 handle_P2Rank_output.py pymol_session

	7. separate_pockets_from_concavity_output.py
		ConCavity outputs predicted binding sites in one pdb file. This scripts separates them into separate pdb files.

		for every concavity_pdb in directory;
		do
		python3 separate_pockets_from_concavity_output.py concavity_pdb

C) Evaluation of methods' performance.
	1. calculate_dcc.py
		Calculates center-to-center distance (DCC) between the predicted binding site and the actual ligand position, saves results in dcc.txt

		for every predicted protein pocket;
		do
		python3 calculate_dcc.py true.pdb predicted.pdb

	2. calculate_dvo.py
		Calculates discretized volume overlap (DVO) between the predicted binding site and the actual ligand position, saves results in dvo.txt.

		for every predicted protein pocket;
		do
		python3 calculate_dvo.py true.pdb predicted.pdb

	3. extract_dcc_value_of_top1_predicted_site.py
		Extracts top-1 DCC predictions from dcc.txt file for every protein, saves results in dcc_top1.csv.

	4. extract_dvo_value_of_top1_predicted_site.py
		Extracts top-1 DVO predictions from dvo.txt file for every protein, saves results in dvo_top1.csv.

	5. get_predicted_sites_passing_dcc_threshold.py
		Gets the predicted pocket names from dcc.txt that passed the threshold of DCC <= 4.0, saves them in dcc_passed.csv.

	6. get_predicted_sites_passing_dvo_threshold.py
		Gets the predicted pocket names from dvo.txt that passed the threshold of DVO >= 0.2, saves them in dvo_passed.csv.

	7. get_topn_dcc_success_rates_for_every_protein_prediction.py
Evaluates top 7 predicted pockets for every protein from dcc_passed.csv. If anyone out of 7 passed DCC threshold, it is assigned a value of 100, saves results in top_n_dcc.csv.

	8. get_topn_dvo_success_rates_for_every_protein_prediction.py
Evaluates top 7 predicted pockets for every protein from dvo_passed.csv. If anyone out of 7 passed DVO threshold, success rate is assigned to 100, saves results in top_n_dvo.csv.

	9. normalize_dcc_values.py
		Gets the exponential function of the negative dcc value divided by ten to fit it in the range between 0 to 1 for distribution plots. Takes dcc_top1.csv and saves results in dcc_exp_top1.csv.

	10. calculate_success_rates_across_protein_dataset.py
		Calculates top-n success rates for the whole protein dataset. Combines top_n_dcc.csv/top_n_dvo.csv for every protein, calculates number of successful cases for top 7 predictions divided by total number of proteins in a dataset.

D) Visualization of results.
	1. plot_histogram_with_number_of_binding_sites_along_membrane_Zaxis.py
		Builds histogram plot showcasing the number of binding sites along the membrane Z-axis.

	2. plot_barplot_with_method_performance_on_different_datasets.py
		Builds barplots to compare method performance on different datasets.

	3. plot_horizontal_barplot_with_success_rates_per_method.py
		Builds horizontal barplots to compare success rates of binding site prediction methods.

	4. plot_pieplots_with_average_residue_composition_of_binding_sites.py
		Builds pie plots showcasing average amino acid type composition of the binding sites.

	5. plot_violinplots_with_dcc/dvo/ligandproperties_distributions_across_prediction_methods.py
		Builds violin plots showing distribution of DCC/DVO values across binding site prediction methods/ligand properties.
		
	6. plot_violinplots_with_residues_conservation_scores_distribution.py
		Builds violin plots showcasing distribution of residues conservation scores.

		
