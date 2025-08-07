import os
import sys
import json

print(os.getcwd())
print(os.path.dirname(os.path.abspath(sys.argv[0])))

current_directory = os.path.dirname(os.path.abspath(sys.argv[0]))

file = open(current_directory+"\\relationships.tmdl","r")

relationships = dict()
links = []
node_set = set()
nodes = []

current_relationship =  ""

def clean(text):
    cleaned = text.split(": ")[1].split(".")[0]
    if cleaned[0] == "'" and cleaned[-1] == "'":
        cleaned = cleaned[1:-1]
    elif cleaned.startswith("LocalDateTable"):
        cleaned = "LocalDateTable"
    return cleaned

for line in file:
    if line.startswith("relationship"):
        current_relationship = line.split()[1]
        relationships[current_relationship] = {}
    elif line.strip().startswith("fromColumn"):
        relationships[current_relationship]["target"] = clean(line)
        node_set.add(clean(line))
    elif line.strip().startswith("toColumn"):
        relationships[current_relationship]["source"] = clean(line)
        node_set.add(clean(line))

for node in node_set:
    nodes.append({"name": node})

for link in relationships.values():
    links.append(link)

graph = { "nodes": nodes, "links": links}

if not os.path.exists(current_directory + '\\files'):
    os.makedirs(current_directory + '\\files')

with open(current_directory+"\\files\\graph.json", "w") as json_output:
    json_output.write(json.dumps(graph))