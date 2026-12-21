def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    dictionary={}
    for i ,v in enumerate(ordering):
        dictionary[v]=i

    new_list=[]
    for i in values:
        
        new_list.append(dictionary[i])
    return new_list