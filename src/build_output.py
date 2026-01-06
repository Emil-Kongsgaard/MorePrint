
import json
import os

def buildOutput(input):
    #input is a string of characters [a-zA-Z0-9].
    #output is a 2D tuple. eg: (("1","4","7"),("2","5","8"),("3","6","9"))
    # we must convert the input to big letters to be printed in the terminal.
    # we should do this by loading a "font" of all big letters in json format.
    # the font should be using this format: 
    # {letter: a,
    #  style : normal/italic/bold
    #  size : (xx,yy),
    # coordinates: ((xx,yy),(xx,yy),(xx,yy),etc)}
    # the coordinates should be sorted with highest YY' value and lowest X value.
    # the coordinates should represent the where the letter should be placed on the line. 
    # eg: (11,2) tells us that the letter should be eleven lines tall 
    # and that the second place of that line should contain a char. : Print (" X")
    
    # 1: load the font
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "..", "data", "font.json")

    with open(file_path, "r") as f:
        font = json.load(f)

    output = []
    for char in input:
        #find char in font
        font[char]
        x = font[char]["size"][0]
        y = font[char]["size"][1]
        coordinates = tuple(font[char]["coordinates"])
        # it would be prudent to sort the 2D array/list before making it into tuple
        out = [] 
        for index in range(len(coordinates)):
            out_string = ""
            trailing_whitespaces = x - coordinates[index][1]
            leading_whitespaces = coordinates[index][1] - 1
            if trailing_whitespaces + leading_whitespaces + 1 != x:
                raise ValueError("Coordinate size does not match font size.")
            out_string =" " * leading_whitespaces + char + " " * trailing_whitespaces
            out.append(out_string)

        output.append(tuple(out))

    return tuple(output)
if __name__ == '__main__':
    result = buildOutput("a")
    print(result)