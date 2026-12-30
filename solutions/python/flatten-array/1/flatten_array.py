def flatten(iterable):
    newlist = []
    if any(isinstance(item, list) for item in iterable) == True:
       for element in iterable:
           if type(element) == list:
              newlist.extend(item for item in element)
           else:
              newlist.append(element)
              newlist = [item for item in newlist if item is not None]
       return(flatten(newlist))
    else:
       iterable = [item for item in iterable if item is not None]
       return (iterable)
        

        
        
