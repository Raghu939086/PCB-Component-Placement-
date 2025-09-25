# PCB Component Placement 

## 📌 Project Overview
This project is a solution to the PCB Component Placement Assignment.  
The goal is to place PCB components on a 50x50 board while satisfying hard constraints (must pass) and optimizing soft constraints (better placement scores).

The project consists of:  
- `utils.py` → Provided utility module for validation, scoring, and visualization.  
- `solver.py` → Implementation of a solver that generates valid placements automatically.  
- `output/` → Stores generated placement images.  
- `README.md` → Documentation and usage instructions.

## 🎯 Assignment Constraints

### Hard Constraints (must be satisfied ✅)
- **Boundary Constraint** → All components must fit inside the 50×50 board.  
- **No Overlapping** → Components cannot overlap.  
- **Edge Placement** → USB + MikroBus connectors must be placed on board edges.  
- **Parallel Placement** → Two MikroBus connectors must be on opposite edges, parallel.  
- **Proximity Constraint** → Crystal must be within 10 units of the Microcontroller.  
- **Global Balance** → Center of mass (all components) must be within 2 units of board center.  
- **Keep-Out Zone** → Path from Crystal to Microcontroller must not intersect USB’s restricted zone.

### Soft Constraints (optimized but not mandatory)
- **Compactness** → Minimize bounding box area.  
- **Centrality** → Place Microcontroller near the center of the board.

## 🗂 Project Structure
pcb_assignment/
│── README.md # Documentation (this file)
│── requirements.txt # Dependencies
│── utils.py # Provided validation & plotting functions
│── solver.py # Placement solver implementation
│── output/
│ └── placement.png # Generated placement visualization

text

## ⚙️ Requirements
- Python 3.10+  
- Dependencies:
  - matplotlib

Install dependencies:
pip install -r requirements.txt

text

## ▶️ How to Run
1. Open terminal in project root folder.  
2. Run the solver:
python solver.py

3. The script will:  
   - Generate a placement dictionary.  
   - Validate it using `utils.py`.  
   - Print a detailed validation report.  
   - Save visualization to `output/placement.png`.  
   - Show the placement visualization via a pop-up window.

## ✅ Example Output
Validation report sample:
--- Running Detailed Hard Constraint Validation ---
Boundary Constraint : ✅ PASSED
No Overlapping : ✅ PASSED
Edge Placement : ✅ PASSED
Parallel Placement : ✅ PASSED
Proximity Constraint : ✅ PASSED Actual distance: 5.00 (Limit: 10.0)
Global Balance : ✅ PASSED CoM dist from center: 1.85 (Limit: 2.0)
Keep-Out Zone : ✅ PASSED Path is clear
✅ Placement is valid!


## 📊 Visualization
The generated placement plot figure  includes:  
- Board grid (50×50)  
- Components in distinct colors with labels:  
  - USB Connector (red)  
  - Microcontroller (blue)  
  - Crystal (orange)  
  - MikroBus Connectors (purple shades)  
- Proximity circle around Microcontroller  
- Keep-Out zone near USB

## 🚀 Improvements
- Current solver uses a heuristic random search.  
- Future work could include:  
  - Genetic algorithms or simulated annealing.  
  - Scoring-based optimization for better placements.  
  - Scaling to larger boards and more components.

