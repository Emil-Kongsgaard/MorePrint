import src.validate_input as vi
import src.build_output as bo
import src.print_output as po

def bigprint(input_text):
    """
    Prints input text in big letters in the terminal.
    Supports all letters, numbers and !?.-
    """
    vi.validate_input(input_text)
    output_tuple = bo.buildOutput(input_text)
    po.printOutput(output_tuple)
    #TODO: 
    # handle font size? (10)
    # Option to toggle boxed text
    # Option for Big letters made of small letters
    # Option for different fonts/styles.
    # Option for different colors.??
    # Option for another character to be used?
    
    #TODO:
    # Technical:

    # handle linebreaks?
    # Unicode characters?

    #TODO: 
    # Create GUI for Update and personalize fonts

if __name__ == "__main__":
    bigprint("b")
