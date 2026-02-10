import ast
import os
import json

def parse_python_file(file_path):
    with open(file_path, "r") as file:
        source_code = file.read()

        tree = ast.parse(source_code)
        functions = []
        classes = []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)

            if isinstance(node, ast.ClassDef):
                classes.append(node.name)

    return functions, classes

def parse_project(folder_path):
    project_structure = {}

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".py"):
                full_path = os.path.join(root,file)

                funcs, clss = parse_python_file(full_path)

                project_structure[file] = {
                    "functions" : funcs,
                    "classes" : clss
                }
    return project_structure

def save_structure(structure, output_path):
    with open(output_path, "w") as json_file:
        json.dump(structure, json_file, indent = 4)              

if __name__ == "__main__":
    project_path = "../sample_project"
    output_file = "../docs/structure.json"

    structure = parse_project(project_path)
    save_structure(structure, output_file)

    print("Structured saved to ", output_file)
