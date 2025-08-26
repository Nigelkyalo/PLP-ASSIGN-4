def read_and_modify_file():
    # Ask user for filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening and reading the file
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content (example: make everything uppercase)
        modified_content = content.upper()

        # Write modified content into a new file
        with open("output.txt", "w") as new_file:
            new_file.write(modified_content)

        print("File has been read, modified, and saved as 'output.txt'.")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Run the program
read_and_modify_file()
