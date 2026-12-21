def is_valid(isbn):
    isbn = isbn.replace('-', '')
    if any(c.isalpha() and c != "X" for c in isbn):
       return False

    if "X" in isbn[:-1]:
       return False
    
    isbnlist = list(isbn)
    isbnlist = ['10' if item == 'X' else item for item in isbnlist] 
    if len(isbnlist) != 10:
        return (False)

   
     
    
    total = 0
    factor = 10
    for i in range (0,10):
       total = total + (int(isbnlist[i]) * factor)
       factor = factor - 1 
        
    if total % 11 == 0:
        return (True)
    else:
        return (False)

    
    
