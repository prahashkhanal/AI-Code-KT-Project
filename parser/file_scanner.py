import os
def scan_python_files(folder_path):
    python_files = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            full_path = os.path.join(root, file)
            python_files.append(full_path)
    
    return python_files

if __name__ == "__main__":
    project_path = "../sample_project"
    files = scan_python_files(project_path)

    print("Python files found: ")
    for f in files:
        print(f)

        