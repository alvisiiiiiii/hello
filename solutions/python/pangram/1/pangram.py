def is_pangram(sentence):
    
    sentence_lower = sentence.lower()
    letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

    total = 0
    for element in letters:
        if element in sentence_lower:
           total += 1

    if total == 26:
        return (True)
    else:
        return (False)
    