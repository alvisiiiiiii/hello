def is_isogram(phrase):
    phrase = phrase.replace('-', '')
    phrase = phrase.replace(' ', '')
    
    if len(phrase.lower()) == len(set(phrase.lower())):
       return (True) 
    else:
       return (False)
