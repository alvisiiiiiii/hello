def to_rna(dna_strand):
    l = list(dna_strand)
    rnastrand = []

    for element in l:
        if element == 'G':
           rnastrand.append('C')
        elif element == 'C':
           rnastrand.append('G')
        elif element == 'T':
           rnastrand.append('A')
        elif element == 'A':
           rnastrand.append('U')
    return (''.join(rnastrand))
