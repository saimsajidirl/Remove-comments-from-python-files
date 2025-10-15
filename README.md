# Universal Comment Remover

A Python script that removes comments (single-line and multi-line) from Python source code files while preserving string literals, docstrings, and code structure.

Created by Muhammad Saim

## Overview

This tool scans through Python files in a directory and removes all comments (lines starting with `#`) while intelligently preserving comments that appear within string literals. It's designed to clean Python codebases by removing comments while maintaining the functional code and docstrings. Note that this script intentionally preserves docstrings as they are often essential parts of the code.

## Features

- Removes single-line and multi-line comments from Python files while preserving string literals and docstrings
- Recursively processes all Python files in a directory
- Skips common directories like `.git`, `__pycache__`, `.venv`, etc.
- Validates Python syntax before and after processing
- Provides detailed processing feedback
- Safety confirmation before processing

## How It Works

The script parses each Python file and removes comments by:

1. Checking each line for the `#` character
2. Determining if the `#` is inside a string literal or is an actual comment
3. Removing everything from the comment marker `#` to the end of the line
4. Preserving whitespace formatting
5. Validating that the resulting code is still syntactically correct

## Usage

1. Place the `clean_comments.py` script in the root directory of the project you want to process
2. Run the script:
   ```bash
   python clean_comments.py
   ```
3. Confirm the operation when prompted
4. The script will process all `.py` files in the current directory and subdirectories

## Safety

⚠️ **Warning**: This operation modifies files in place and cannot be undone. This script may cause problems with your code if it fails to identify the comments proper way. Always ensure you have backups or are working with version-controlled code before running this script. Use at your own risk.

## Excluded Directories

The script automatically skips the following directories:
- `.git`
- `__pycache__`
- `.venv`
- `venv`
- `node_modules`
- `.idea`
- `.vscode`

## Requirements

- Python 3.x

## Example

Before processing:
```python
def hello_world():
    # This is a comment
    print("Hello, #world!")  # This comment will be removed
    return True
```

After processing:
```python
def hello_world():
    print("Hello, #world!")
    return True
```

## License

This project is open source and available under the MIT License.