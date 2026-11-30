# DNA Mutation Simulator

An educational Python project for generating single-base DNA substitutions, comparing sequences, and exploring their potential effects on protein sequences.

I am developing this project to practice Python programming and better understand mutation types, sequence comparison, and the relationship between DNA and proteins.

## What the project does

- Compares equal-length DNA sequences.
- Counts transitions and transversions.
- Generates simulated sequences containing one substitution each.
- Compares translated protein sequences using a simplified classification.
- Aggregates results across multiple sequences.

## Project organization

The code is being organized into three files within the same repository:

### `sequence_analysis.py`

Contains the shared analysis and translation functions:

- `dna_comparison()` — compares DNA sequences and counts transitions and transversions.
- `amino_acid_map()` — reads amino acid symbols from the genetic-code file.
- `create_protein_string()` — translates DNA into a protein sequence.
- `protein_comparison()` — compares protein sequences using the current simplified classification.

These functions are shared by file-based comparisons and simulated mutation analysis.

### `mutation_simulation.py`

Contains the mutation-generation functions:

- `mutation_dna()` — introduces a transition or transversion at a specified position.
- `generate_mutations()` — generates multiple independently mutated sequences.

### `main.py`

Coordinates execution:

- Loads the original sequence and other required inputs.
- Runs the simulation or file-based comparisons.
- Calls the shared analysis functions.
- Aggregates and displays results.

File reading and execution loops belong in the entry-point script rather than running automatically when an analysis module is imported. The entry point uses:

```python
if __name__ == "__main__":
    main()
```

## How the simulation works

Each simulated sequence is generated independently from the original sequence. The program selects a random position and replaces its base with either:

- A **transition:** A ↔ G or C ↔ T.
- A **transversion:** a change between a purine and a pyrimidine.

The current code uses a 78% probability of generating a transversion and a 22% probability of generating a transition. These are assumptions for the experiment, not a universal biological mutation rate. The probabilities are currently set in the source code.

Generating 500 sequences produces 500 independent single-substitution examples. Mutations do not accumulate in one sequence, and duplicate examples can occur.

## Requirements and inputs

- Python 3.
- `wildtype.txt` containing the original DNA sequence.
- `genetic_code.tsv` in the format expected by the translation and protein-validation functions.
- Files matching `mutation_*.txt` when running file-based comparisons.

The mutation-generation and comparison code uses Python’s standard-library `random` and `glob` modules.

DNA input currently supports uppercase A, C, G, and T only. Spaces, line breaks, and other characters are rejected by the current validation.

## Running the project

Once the three-file organization is implemented, run the entry-point script from the project directory:

```bash
python main.py
```

The input files must be available at the paths used by the script. Command-line options for choosing files, mutation counts, and probabilities are not yet implemented.

## Results

The analysis calculates aggregate counts of:

- Transitions.
- Transversions.
- Identical protein sequences, currently classified as silent.
- Shorter protein sequences, currently classified as nonsense.
- Other protein differences, currently classified as missense.

The protein categories are simplified rules and require further biological validation.

## Current limitations

- DNA comparison requires equal-length sequences and does not perform alignment.
- The simulation generates substitutions only.
- Protein length alone does not establish that a nonsense mutation occurred.
- Identical protein sequences do not establish that a DNA mutation occurred.
- Invalid inputs can return zero counts, making errors difficult to distinguish from valid results.
- The genetic-code file is repeatedly loaded during protein comparisons.
- Random simulations are not yet configured with a reproducible seed.
- This project does not infer variants from sequencing-read evidence or calculate confidence in variant calls.
- The project has not been validated for research or clinical use.

## Planned improvements

- Complete the separation of analysis, simulation, and execution code.
- Test examples with known mutation effects.
- Improve protein-effect classification.
- Separate invalid inputs from valid results.
- Add reproducible random-number generation.
- Improve file handling and input cleanup.
- Load the genetic-code mapping once and reuse it.
- Add command-line arguments and clearer output summaries.

## Project status

In development.
