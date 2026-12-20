
# ===============================
# -------- IMPORTS --------------
# ===============================

# Import the Streamlit library for app interface building; Assign st as short for Streamlit
import streamlit as st

# Import the library for interactive 3D molecular visualization
import py3Dmol

# Import the module for retrieving molecular structure files online
import urllib.request

# =========================================
# ----- TRUE SOURCE APP FORMATTING -------
# =========================================

# General application layout
application_layout = 'wide'
number_of_columns = 2

# Tabs formatting
tabs_font_size = 16

# Molecular viewer dimensions
viewer_width = '100%'
viewer_height = 400
iframe_height = 430

# Container formatting
viewer_borders = True

# Molecular visualization colors
chain_a_color = '#00BFFF'
chain_b_color = '#FFA500'
ligand_colorscheme = 'greenCarbon'
binding_pocket_colorscheme = 'cyanCarbon'

# Molecular legend colors
ligand_legend_color = '#008000'
binding_pocket_color = '#007E80'

# Molecular legend font size
legend_font_size = 17

# Molecular residue label formatting
residue_label_font_size = 13
residue_label_font_color = 'black'
residue_label_background = False
residue_label_in_front = True

# Individual residue colors
residue_colors = {
    253: '#008B8B', 
    286: '#D13C98', 
    315: '#E07800', 
    317: '#2458D3', 
    318: '#793CB5', 
    381: '#D52B2B'
}

# Initial camera magnification 
binding_pocket_initial_zoom = 0.8

# =====================================
# ----- APPLICATION BEGINS HERE -------
# =====================================

# Configure the application to utilize the full browser width
st.set_page_config(layout=application_layout)

# Apply font sizing to Markdown text
st.html(f"""
<style>
    div[data-testid="stMarkdownContainer"] p {{
        font-size: {legend_font_size}px;
    }}
</style>
""")

# Specify the URL of the imatinib-c-Abl kinase PDB file
protein_structure_url= "https://files.rcsb.org/download/1IEP.pdb"

# Retrieve and convert the PDB file contents into readable text
with urllib.request.urlopen(protein_structure_url) as protein_file:
    protein_structure_data = protein_file.read().decode("utf-8")

# Display the main heading of the application
st.title("Personal Scientific Workspace") 

# ===========================
# --------- TABS ------------
# ===========================

# Create navigation tabs for the two application modes
science_mode, development_mode = st.tabs(["Science Mode", "Development Mode"])

# =========================
# ----- Science Mode ------
# =========================

# Define the content displayed inside Science Mode
with science_mode:
    st.header("Molecular Analysis")

    # Create two equally sized columns for molecular visualization
    left_column, right_column = st.columns(number_of_columns)

# =============================
# -------- Left Column --------
# =============================

# ---------------------------------Overall Structure Window-------------------------------
    
    # Define the content of the left column
    with left_column:
        with st.container(border=viewer_borders):
            st.subheader("Overall Structure")

            # Display a color-coded legend for the overall structure viewer
            st.markdown(f':color[■ Chain A]{{foreground="{chain_a_color}"}} | :color[■ Chain B]{{foreground="{chain_b_color}"}} | :color[■ Imatinib]{{foreground="{ligand_legend_color}"}}')

            # Initialize the overall protein structure viewer
            overall_structure_viewer = py3Dmol.view(width=viewer_width, height=viewer_height)

            # Load the PDB structure data into the viewer
            overall_structure_viewer.addModel(protein_structure_data, "pdb")

            # Clear all default molecular representaions 
            overall_structure_viewer.setStyle({}, {})

            # Display Chain A as a blue cartoon structure
            overall_structure_viewer.setStyle({"chain": "A"}, {"cartoon": {"color": chain_a_color}})

            # Display Chain B as an orange cartoon structure
            overall_structure_viewer.setStyle({"chain": "B"}, {"cartoon": {"color": chain_b_color}})

            # Display imatinib using a green carbon stick representation
            overall_structure_viewer.addStyle({"resn": "STI"}, {"stick": {"colorscheme": ligand_colorscheme}})

            # Adjust the camera to fit the molecular structure 
            overall_structure_viewer.zoomTo()

            # Embed the interactive molecular viewer into the application
            st.iframe(overall_structure_viewer.write_html(), height=iframe_height)

# ------------------------Individual Residues Window------------------------------------------

        with st.container(border= viewer_borders):
            st.subheader("Individual Residues")

            # Display the color-coded legend 
            # Display the color-coded legend
            st.markdown(
                f':color[■ TYR 253]{{foreground="{residue_colors[253]}"}} | '
                f':color[■ GLU 286]{{foreground="{residue_colors[286]}"}} | '
                f':color[■ THR 315]{{foreground="{residue_colors[315]}"}} | '
                f':color[■ PHE 317]{{foreground="{residue_colors[317]}"}} | '
                f':color[■ MET 318]{{foreground="{residue_colors[318]}"}} | '
                f':color[■ ASP 381]{{foreground="{residue_colors[381]}"}}'
)

            # Initialize the Individual Residue Viewer
            individual_residue_viewer=py3Dmol.view(width=viewer_width, height=viewer_height)

            # Load the PDB file data here - same data file for all viewers 
            individual_residue_viewer.addModel(protein_structure_data, 'pdb')

            # Clear all default molecular representations (default formatting from source file)
            individual_residue_viewer.setStyle({}, {})

            # Display individual residues using their assigned colors 
            for residue_number, residue_color in residue_colors.items(): 
                individual_residue_viewer.setStyle(
                    {'chain': 'A', 'resi':residue_number, 'hetflag': False}, 
                    {'stick': {'color': residue_color}}
                )

            # Adjust the camera to fit the structure 
            individual_residue_viewer.zoomTo({
                'chain': 'A',
                'resi': list(residue_colors),
                'hetflag': False
                })

            # Embed the molecular viewer into the application
            st.iframe(individual_residue_viewer.write_html(), height=iframe_height)    

# ================================
# --------- Right Column ---------
# ================================

# --------------------------------Binding Pocket Window----------------------------------------

    # Define the content of the right column
    with right_column:
        with st.container(border= viewer_borders):
            st.subheader("Binding Pocket")

            # Color-Coded Legend For This Viewer Window
            # Display the color-coded legend
            st.markdown(
                f':color[■ Imatinib]{{foreground="{ligand_legend_color}"}} | '
                f':color[■ Binding Pocket Residues]{{foreground="{binding_pocket_color}"}}'
            )

            # Initialize the binding pocket viewer
            binding_pocket_viewer = py3Dmol.view(width=viewer_width, height=viewer_height)

            # Load the PDB structure data into the viewer
            binding_pocket_viewer.addModel(protein_structure_data, 'pdb')

            # Clear all default molecular representations
            binding_pocket_viewer.setStyle({}, {})

            # Identify the imatinib molecule associated with Chain A
            ligand_selection = {'chain': 'A', 'resn': 'STI'}

            # Display the selected imatinib molecule 
            binding_pocket_viewer.setStyle(ligand_selection, {'stick': {'colorscheme': ligand_colorscheme}})

            # Identify protein residues within 5 angstroms of imatinib
            binding_pocket_selection = {
                'chain': 'A', 
                'hetflag': False, 
                'within': {
                    'distance': 5, 
                    'sel': ligand_selection
                }, 
                'byres': True
            }

            # Display the selected binding pocket residues using cyan carbon sticks
            binding_pocket_viewer.setStyle(binding_pocket_selection, {'stick': {'colorscheme': binding_pocket_colorscheme}})

           # Specify the positions of the residue labels relative to the residues
            residue_label_offsets = {
                253: (5, 2),
                286: (5, -1),
                315: (-8, -1),
                317: (-3, 5),
                318: (-7, 1),
                381: (7, -1)
            }

            # Locate the selected residue alpha-carbon atoms
            for atom_line in protein_structure_data.splitlines():

                if (
                    atom_line.startswith("ATOM")
                    and atom_line[21] == "A"
                    and atom_line[12:16].strip() == "CA"
                ):

                    residue_number = int(atom_line[22:26])

                    if residue_number in residue_label_offsets:

                        residue_name = atom_line[17:20].strip()

                        x = float(atom_line[30:38])
                        y = float(atom_line[38:46])
                        z = float(atom_line[46:54])

                        offset_x, offset_y = residue_label_offsets[residue_number]

                        residue_position = {
                            'x': x, 'y': y, 'z': z
                        }

                        label_position = {
                            'x': x + offset_x,
                            'y': y + offset_y,
                            'z': z
                        }

                        # Add an arrow pointing toward the residue
                        binding_pocket_viewer.addArrow({
                            'start': label_position,
                            'end': residue_position,
                            'radius': 0.10,
                            'color': '#606060'
                        })

                        # Display the residue name beside the arrow
                        binding_pocket_viewer.addLabel(
                            f'{residue_name} {residue_number}',
                            {
                                'position': label_position,
                                'fontSize': residue_label_font_size,
                                'fontColor': residue_label_font_color,
                                'showBackground': False,
                                'inFront': True,
                                'alignment': (
                                    'centerRight' if offset_x < 0
                                    else 'centerLeft'
                                )
                            }
                        )

            # Center the camera on the selected imatinib molecule
            binding_pocket_viewer.zoomTo(ligand_selection)

            # Reduce the initial magnification to provide padding - so it doesn't get cut off
            binding_pocket_viewer.zoom(binding_pocket_initial_zoom)

            # Embed the interactive binding pocket viewer into the application
            st.iframe(binding_pocket_viewer.write_html(), height=iframe_height)

# --------------------------Isolated Ligand ------------------------------

        with st.container(border= viewer_borders):
            st.subheader("Isolated Ligand")

            # Color-coded legend 
            # Display the color-coded legend
            st.markdown(
                f':color[■ Imatinib]{{foreground="{ligand_legend_color}"}}'
            )

            # Creating the viewer 
            isolated_ligand=py3Dmol.view(height=viewer_height, width=viewer_width)

            # Load the PDB data 
            isolated_ligand.addModel(protein_structure_data, 'pdb')

            # Clear the default style 
            isolated_ligand.setStyle({},{})

            # Configure the display with the formatting you want
            isolated_ligand.setStyle(ligand_selection, {'stick':{'colorscheme': ligand_colorscheme}})

            # Adjusting the camera 
            isolated_ligand.zoomTo(ligand_selection)

            # Embed viewer into the app 
            st.iframe(isolated_ligand.write_html(), height= iframe_height)

# ===========================
# ---- DEVELOPMENT MODE -----
# ===========================

# Define the content displayed inside Development Mode 
with development_mode:
    with st.container(border= viewer_borders):
        st.header("Source Code")

