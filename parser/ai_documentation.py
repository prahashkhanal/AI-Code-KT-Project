import os
import json
from openai import OpenAI

# Create client using environment variable
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def load_structure(json_path):
    with open(json_path, "r") as file:
        return json.load(file)

def generate_documentation(function_name):
    prompt = f"Explain in simple words what a Python function named '{function_name}' usually does."

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    structure_path = "../docs/structure.json"
    output_path = "../docs/documentation.json"

    structure = load_structure(structure_path)
    documentation = {}

    for file, details in structure.items():
        documentation[file] = {}
        for func in details["functions"]:
            documentation[file][func] = generate_documentation(func)

    with open(output_path, "w") as out_file:
        json.dump(documentation, out_file, indent=4)

    print("AI documentation saved to", output_path)
