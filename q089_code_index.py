# Q89: index a codebase by function and class, so the
# assistant retrieves whole, named units of code.
# Runs with plain Python (uses the ast module).
import ast
import pathlib

def index_file(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef,
                             ast.AsyncFunctionDef,
                             ast.ClassDef)):
            yield {"file": path.name, "name": node.name,
                   "line": node.lineno,
                   "end": node.end_lineno,
                   "doc": (ast.get_docstring(node) or "")
                   .split("\n")[0]}

index = []
for path in sorted(pathlib.Path(".").glob("q0*.py")):
    try:
        index.extend(index_file(path))
    except SyntaxError:
        pass

def search(term):
    t = term.lower()
    return [s for s in index
            if t in s["name"].lower() or t in s["doc"].lower()]

print(f"indexed {len(index)} functions and classes")
for hit in search("retry")[:5]:
    print(f"{hit['file']}:{hit['line']}-{hit['end']} "
          f"{hit['name']}  {hit['doc']}")
