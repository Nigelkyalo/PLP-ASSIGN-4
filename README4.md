

# File Read & Write Challenge 🖋️

## Overview

A simple Python program that reads a file, modifies its content (converts to uppercase), and writes the result to a new file `output.txt`. It includes error handling for missing files, permission issues, and unexpected errors.

## Usage

1. Save the code in `file_modifier.py`.
2. Run:

   ```bash
   python file_modifier.py
   ```
3. Enter the filename when prompted.
4. The modified content will be saved to `output.txt`.

## Example

Input file `sample.txt`:

```
Hello World!
This is a test.
```

Output file `output.txt`:

```
HELLO WORLD!
THIS IS A TEST.
```

## Error Handling

* File not found → `Error: The file 'filename' does not exist.`
* Permission denied → `Error: You don't have permission to read 'filename'.`
* Other issues → Displays the error message.

--
