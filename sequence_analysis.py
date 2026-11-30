import glob
wildtype_open = open("wildtype.txt", "r")
wildtype = wildtype_open.read()
wildtype_open.close()
mutation_1_open = open("mutation_1.txt", "r")
mutation_1 = mutation_1_open.read()
mutation_1_open.close()

def dna_comparison(wildtype, mutation_1):
    transitions = 0
    transversions = 0
    if len(wildtype) != len(mutation_1):
        print("ERROR - The two DNA sequences are different lengths")
        return transitions, transversions
    else:
        DNA_characters = ['A', 'T', 'C', 'G']
        for letter in wildtype + mutation_1:
            if letter not in DNA_characters:
                print("ERROR - Characters not representing a DNA base")
                return transitions, transversions
        for index in range(len(wildtype)):
            if wildtype[index] != mutation_1[index]:
                purines = ['A', 'G']
                pyrimidines = ['C', 'T']
                if wildtype[index] in purines and mutation_1[index] in purines:
                    transitions += 1
                elif wildtype[index] in pyrimidines and mutation_1[index] in pyrimidines:
                    transitions += 1
                else:
                    transversions += 1   
        return transitions, transversions

mutation_list = glob.glob("mutation_*.txt")
other_transitions = 0
other_transversions = 0
for file in mutation_list:
    opened_file = open(file, "r")
    read_file = opened_file.read()
    opened_file.close()
    new_transitions, new_transversions = dna_comparison(wildtype, read_file)
    other_transitions += new_transitions
    other_transversions += new_transversions
    

def amino_acid_map(genetic_code):
    acids = []
    code = open(genetic_code, 'r')
    gene_code = code.readlines()
    code.close()
    for ln in gene_code:
        tokens = ln.split()
        if tokens[1] in acids:
            continue
        else:
            acids.append(tokens[1])
    return acids

def protein_comparison(wildtype_protein_sequence, mutated_protein_sequence):
    silent = 0
    missense = 0
    nonsense = 0
    new_map = amino_acid_map('genetic_code.tsv')
    for amino in wildtype_protein_sequence:
        if amino not in new_map:
            print("Non-protein character found")
            return silent, missense, nonsense
    
    for amino in mutated_protein_sequence:
        if amino not in new_map:
            print("Non-protein character found")
            return silent, missense, nonsense
    if mutated_protein_sequence == wildtype_protein_sequence:
        silent +=1
    elif len(mutated_protein_sequence) < len(wildtype_protein_sequence):
        nonsense += 1
    elif mutated_protein_sequence != wildtype_protein_sequence:
        missense += 1
    return silent, missense, nonsense


wildtype_protein = create_protein_string(wildtype)
other_silent = 0
other_missense = 0
other_nonsense = 0
for other_file in mutation_list:
    new_open_file = open(other_file, 'r')
    new_read_file = new_open_file.read()
    new_open_file.close()
    mutated_protein = create_protein_string(new_read_file)
    new_silent, new_missense, new_nonsense = protein_comparison(wildtype_protein, mutated_protein)
    other_silent += new_silent
    other_missense += new_missense
    other_nonsense += new_nonsense
