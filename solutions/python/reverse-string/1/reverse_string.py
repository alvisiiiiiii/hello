def reverse(text):
    l = list(text)
    lenl = len(l)
    revlist = []
    for i in range (0, lenl):
        revlist.insert(0, l[i])

    word = ''.join(revlist)
    return (word)
    
    
