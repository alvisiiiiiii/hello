def find_anagrams(word, candidates):
    anagrams = []

    if len(candidates) == 1:
        return ([])
      
    for element in candidates:
        if sorted(list(word.lower()))== sorted(list(element.lower())) and word.lower() != element.lower():
            anagrams.append(element)

    return anagrams
           
        

    
        