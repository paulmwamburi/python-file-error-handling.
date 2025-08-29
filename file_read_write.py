# Read from a file and write modified content to a new file
try:
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Example modification: convert text to uppercase
    modified_content = content.upper()

    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File has been read and modified successfully.")

except FileNotFoundError:
    print("Input file not found. Please make sure 'input.txt' exists.")
