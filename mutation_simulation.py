import random
def mutation_dna(wildtype, index, mutation_type):
    something = ""
    dna_bases = ['A', 'C', 'G', 'T']
    purine = ['A', 'G']
    pyrimidine = ['C', 'T']
    for bases in wildtype:
        if bases not in dna_bases:
            print("ERROR - non-DNA character found")
            return something
    if index >= len(wildtype) or index < 0:
        print("ERROR - The mutation index is out of range")
        return something
    elif mutation_type != 1 and mutation_type != 0:
        print("ERROR - unknown mutation type")
        return something
    elif mutation_type == 0:
        if wildtype[index] in purine:
            new_base = purine[0] if wildtype[index] == purine[1] else purine[1]
        elif wildtype[index] in pyrimidine:
            new_base = pyrimidine [0] if wildtype[index] == pyrimidine[1] else pyrimidine [1]
    elif mutation_type == 1:
        if wildtype[index] in pyrimidine:
            new_base = random.choice(purine)
        elif wildtype[index] in purine:
            new_base = random.choice(pyrimidine)
    something = wildtype[:index] + new_base + wildtype[index + 1:]
    return something

def generate_mutations(wildtype, x):
    mutated_strings = []
    for i in range(x):
        index_position = random.randrange(0, len(wildtype))
        transversion_frequency = random.random() < .78
        if transversion_frequency:
            mutation = mutation_dna(wildtype, index_position, 1)
            mutated_strings.append(mutation)
        else: 
            mutation = mutation_dna(wildtype,index_position, 0)
            mutated_strings.append(mutation)
    return mutated_strings

mutated_strings_list = generate_mutations(wildtype, 500)

other_transitions = 0
other_transversions = 0
for file in mutated_strings_list:
    new_transitions, new_transversions = dna_comparison(wildtype, file)
    other_transitions += new_transitions
    other_transversions += new_transversions

wildtype_protein = create_protein_string(wildtype)
other_silent = 0
other_missense = 0
other_nonsense = 0
for other_file in mutated_strings_list:
    mutated_protein = create_protein_string(other_file)
    new_silent, new_missense, new_nonsense = protein_comparison(wildtype_protein, mutated_protein)
    other_silent += new_silent
    other_missense += new_missense
    other_nonsense += new_nonsense
