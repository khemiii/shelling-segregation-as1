# Schelling Segregation Model

A simple Python implementation of the **Schelling Segregation Model** to simulate how local neighborhood preferences can lead to large-scale segregation patterns.
This project models residential segregation using a grid-based agent system.
Agents belong to one of two groups (**red** or **blue**) and evaluate their satisfaction based on the composition of their neighboring cells.

## Installation / Prerequisites

Required software: Python 3.9, Visual Studio

Clone the repository:
            bash id="z08c1s"
            git clone https://github.com/yourusername/schelling-segregation-model.git
            cd schelling-segregation-model

Install dependencies:
            bash id="f1r0e6"
            pip install numpy matplotlib

## Usage

Run the simulation:

bash id="6oqxzr"
python schelling_model.py


The script performs the following steps:

* Create the initial grid
* Display the initial state
* Simulate agent movements
* Calculate the segregation levels
* Display the final state

The report on the model is available in the Markdown file ‘report.md’. The corresponding figures can be viewed in the ‘images’ folder.

## Repository Structure

- `report.md` – Report
- `images/` – JPG images for the report
- `main.py` – Code

## Contact

University of Graz, Institute for Environmental Systems Science
Denzel, Nella; 
Klammer, Marina; 
Karahodžić, Esma; 
Ramljak, Antonia

## License

This project is for academic and educational purposes.