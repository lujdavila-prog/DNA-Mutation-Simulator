# DNA Mutation Simulator

An educational Python project for generating single-base DNA substitutions, comparing sequences, and exploring their potential effects on protein sequences.

I am developing this project to practice Python programming and better understand mutation types, sequence comparison, and the relationship between DNA and proteins.

## What the project does

- Compares equal-length DNA sequences.
- Counts transitions and transversions.
- Generates simulated sequences containing one substitution each.
- Compares translated protein sequences using a simplified classification.
- Aggregates results across multiple sequences.

## How the simulation works

Each simulated sequence is generated independently from the original sequence. The program selects a random position and replaces its base with either:

- A **transition:** A ↔ G or C ↔ T.
- A **transversion:** a change between a purine and a pyrimidine.

The current simulation assigns a 78% probability to transversions and a 22% probability to transitions. These are configurable assumptions for the experiment, not a universal biological mutation rate.

Generating 500 sequences produces 500 independent single-substitution examples. Mutations do not accumulate in one sequence, and duplicate examples can occur.

## Inputs and requirements

The current implementation uses:

- Python 3.
- `wildtype.txt` containing the original DNA sequence.
- Files matching `mutation_*.txt` for file-based comparisons.
- `genetic_code.tsv` for amino acid validation.
- A `create_protein_string()` function for DNA-to-protein translation.

DNA input currently supports uppercase A, C, G, and T only. Spaces, line breaks, and other characters are rejected by the current validation.

Run the main Python script from the directory containing its input files.

## Current limitations

- DNA comparison requires equal-length sequences and does not perform alignment.
- The simulation generates substitutions only.
- Protein-effect classification is simplified and needs further validation. It currently treats identical protein sequences as silent, shorter sequences as nonsense, and other differences as missense.
- Invalid input can return zero counts, making errors difficult to distinguish from valid results.
- Random simulations are not yet configured with a reproducible seed.
- This is a learning project and has not been validated for research or clinical use.

## Planned improvements

- Test examples with known mutation effects.
- Improve protein-effect classification.
- Separate invalid inputs from valid results.
- Add reproducible random-number generation.
- Improve file handling and input cleanup.
- Produce clearer output summaries.

## Project status

In development.
