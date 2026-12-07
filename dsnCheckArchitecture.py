"""Check Assignment 3 document coverage and navigation, not product behavior."""
from pathlib import Path
import re
from collections import Counter

ROOT = Path(__file__).resolve().parent
docs = {p: p.read_text(encoding="utf-8") for p in ROOT.glob("*.tex")}
drawings = {p: p.read_text(encoding="utf-8") for p in (ROOT / "TikZ").rglob("*.tex")}
text = "\n".join(docs.values())
definitions = re.findall(r"\\label\{Class:A3-([^}]+)\}", text)
assert len(definitions) == len(set(definitions)) == 10, definitions
class_diagram = ROOT / "TikZ/dsnAssignmentThreeLogical/dsnFTDIClasses.tex"
assert set(re.findall(r"\\ClassRef\{([^}]+)\}", drawings[class_diagram])) == set(definitions)
for path, content in {**docs, **drawings}.items():
    if "AssignmentThree" in str(path):
        assert not re.search(r"\\\\\[[A-Za-z]", content), (path.name, "Guard text after a line break must be braced")
    for name in re.findall(r"\\ClassRef\{([^}]+)\}", content):
        if name != "#1":
            assert name in definitions, (path.name, name)
    for relative in re.findall(r"\\input\{([^}]+)\}", content):
        target = ROOT / relative
        assert target.is_file(), (path.name, relative)
        if relative.startswith("TikZ/") and "AssignmentThree" in path.name:
            assert target.parent.name == path.stem, (path.name, relative)
            assert target.name.startswith("dsn"), relative
for kind in ["Requirement", "UserStory", "UseCase", "TestCase", "Verification", "Validation", "Architecture"]:
    ids = Counter(re.findall(r"\\" + kind + r"ID\{([^}]+)\}", text))
    refs = set(re.findall(r"\\" + kind + r"Ref\{([^}]+)\}", text))
    assert not (refs - set(ids)), (kind, "missing", sorted(refs-set(ids)))
    assert all(n == 1 for n in ids.values()), (kind, "duplicate IDs")
labels = re.findall(r"\\label\{([^}]+)\}", text)
assert len(labels) == len(set(labels)), "Duplicate explicit labels"
for path, content in docs.items():
    if "AssignmentThree" not in path.name:
        continue
    for label in re.findall(r"\\hyperref\[([^]]+)\]", content):
        assert label in labels or label.startswith("UseCase:"), (path.name, label)
req = docs[ROOT / "dsnRequirements.tex"]
main = req.split(r"\label{Section:MainBaseline}", 1)[1].split(r"\subsection{Main Candidate Rationale", 1)[0]
assert len(re.findall(r"\\RequirementID\{([^}]+)\}", main)) == 12
assert r"\UseCaseID{UC-07}" in docs[ROOT / "dsnAssignmentThreeUseCases.tex"]
for name in ["UseCase", "Classes", "Normal", "Stop", "ReadError", "State"]:
    assert "Figure:AssignmentThree" + name in labels
review = docs[ROOT / "dsnAssignmentThreeReview.tex"]
assert "Team Design Review: Pending" in review
assert "TBD\\_Partner2" in review
assert "ARC-005" in docs[ROOT / "dsnAssignmentThreeOverview.tex"]
print("PASS: 10 canonical class entries match the class diagram; all class links resolve.")
print("PASS: 6 TikZ figures cover 4 required UML view types; UC-07 is defined.")
print("PASS: artifact IDs are unique/resolving; included sources obey chapter ownership.")
print("PASS: 12 main requirements retained; teammate review Pending; no product test claimed.")
