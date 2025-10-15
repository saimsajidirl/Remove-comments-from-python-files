import os
import ast
import sys


def remove_comments_from_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        ast.parse(content)
        
        lines = content.split('\n')
        processed_lines = []
        
        for line in lines:
            if '#' in line:
                in_string = False
                string_char = None
                escaped = False
                processed_line = ""
                
                for i, char in enumerate(line):
                    if char == '\\' and not escaped:
                        escaped = True
                        processed_line += char
                        continue
                    
                    if not escaped and char in ('"', "'"):
                        if not in_string:
                            in_string = True
                            string_char = char
                        elif char == string_char:
                            if i >= 2 and line[i-2:i+1] == char * 3:
                                if i >= 5 and line[i-5:i+1] == char * 6:
                                    in_string = False
                                    string_char = None
                            else:
                                in_string = False
                                string_char = None
                    
                    if not in_string and char == '#':
                        processed_line = processed_line.rstrip()
                        break
                    
                    processed_line += char
                    escaped = False
                
                processed_lines.append(processed_line)
            else:
                processed_lines.append(line)
        
        result = '\n'.join(processed_lines)
        
        result = result.rstrip() + '\n'
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(result)
            
        return True
        
    except SyntaxError as e:
        print(f"Syntax error in {file_path}: {e}")
        return False
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False


def clean_project_comments(root_directory='.'):
    processed_count = 0
    error_count = 0
    skipped_dirs = {'.git', '__pycache__', '.venv', 'venv', 'node_modules', '.idea', '.vscode'}
    
    print(f"Starting comment removal process in: {os.path.abspath(root_directory)}")
    print("=" * 60)
    
    for root, dirs, files in os.walk(root_directory):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in skipped_dirs]
        
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                print(f"Processing: {file_path}")
                
                if remove_comments_from_file(file_path):
                    processed_count += 1
                    print(f"  ✓ Successfully processed")
                else:
                    error_count += 1
                    print(f"  ✗ Error processing file")
    
    print("\n" + "=" * 60)
    print("COMMENT REMOVAL PROCESS COMPLETE")
    print("=" * 60)
    print(f"Files successfully processed: {processed_count}")
    print(f"Files with errors: {error_count}")
    print(f"Total files processed: {processed_count + error_count}")


if __name__ == "__main__":
    script_directory = os.path.dirname(os.path.abspath(__file__))
    
    print("UNIVERSAL COMMENT REMOVER")
    print("=" * 30)
    print(f"This script will remove comments from all Python files in:")
    print(f"  {script_directory}")
    print("")
    print("Created by Muhammad Saim")
    print("")
    print("WARNING: This operation cannot be undone!")
    print("This script may cause problems with your code if it fails to identify the comments proper way.")
    print("Always keep a backup before using this script.")
    print("Use at your own risk.")
    print("")
    
    response = input("Do you want to proceed? (yes/no): ").strip().lower()
    
    if response in ['yes', 'y']:
        clean_project_comments(script_directory)
        print("\nProcess completed!")
    else:
        print("Operation cancelled.")
        sys.exit(0)
