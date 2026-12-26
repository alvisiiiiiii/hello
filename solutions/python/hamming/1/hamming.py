def distance(strand_a, strand_b):
    if len(strand_a) != len(strand_b):
       raise ValueError("Strands must be of equal length.")

    a = list(strand_a)
    b = list(strand_b)
    l = len(strand_a)
    total = 0
    for i in range (0,l):
        if a[i] != b[i]:
            total += 1

    return total
