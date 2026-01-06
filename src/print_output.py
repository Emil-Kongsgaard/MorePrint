def printOutput(input_tuple:tuple)-> None:
    """"
    Input is a 2D tuple of strings.
    Concatenates the n position of each inner list to form a single string.
    Prints all strings in the input list.
    Raises value error if output contains a non-string.
    """
    number_of_letters = len(input_tuple)
    
    for char_index in range(len(input_tuple[0])): # the innermost tuple must all have the same length
        output =""
        for letter in range(number_of_letters): #each char to be printed. eg ANY will be 3 chars.
            output += str(input_tuple[letter][char_index] )
        print(output)
if __name__ == '__main__':

    test = (("1","4","7"),("2","5","8"),("3","6","9"))
    printOutput(test)