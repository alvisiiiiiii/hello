def commands(binary_str):
    binary = list(binary_str)
    instructionlist = ['wink', 'double blink', 'close your eyes', 'jump']
    returninglist = []
    ind = 0
    for i in range (4,0,-1):
        if binary[i] == '1':
           returninglist.append(instructionlist[ind])
        ind += 1

    if binary[0] == '1':
       return returninglist[::-1]
    else:
       return returninglist     
       
       
        
   