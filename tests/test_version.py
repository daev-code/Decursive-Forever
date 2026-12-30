"""Decursive refuses to load when the version in its .toc and the one in Dcr_DIAG.lua differ,
or when its files don't all carry the same version. Checks both, and the version it shows."""
import pathlib, re, sys
addon = pathlib.Path(__file__).resolve().parent.parent / "Decursive"
read = lambda p: p.read_text(encoding="utf-8", errors="replace")
toc = re.search(r"^## Version: *(\S+)", read(addon / "Decursive.toc"), re.M).group(1)
problems = []
diag = re.findall(r'^local VERSION = "([^"]+)"', read(addon / "Dcr_DIAG.lua"), re.M)
if diag != [toc]:
    problems.append(f"Dcr_DIAG.lua has {diag}, the .toc has {toc}")
shown = re.findall(r'^\s*D\.version = "([^"]+)"', read(addon / "DCR_init.lua"), re.M)
if set(shown) != {toc}:
    problems.append(f"DCR_init.lua has {shown}, the .toc has {toc}")
files = {}
for f in addon.rglob("*"):
    if f.suffix in (".lua", ".xml"):
        for v in re.findall(r'(?:_LoadedFiles\["[^"]+"\]|DecursiveEmbedsxmlCheck) = [^;\n"]*"([^"]+)"', read(f)):
            files.setdefault(v, []).append(f.name)
if len(files) != 1:
    problems.append(f"files carry different versions: {files}")
print("\n".join(problems) or f"ok: {toc}, {sum(map(len, files.values()))} file stamps agree")
sys.exit(bool(problems))
