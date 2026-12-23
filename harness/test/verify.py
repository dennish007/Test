"""Verify the built checklist archive and publish JUnit."""
import subprocess
import sys
from xml.etree.ElementTree import Element, ElementTree, SubElement

artifact, report = sys.argv[1:]
cases = [
    ("AC-01 mixed", ["yes", "no", "yes"], (0, "2/3 complete\n", "")),
    ("AC-02 all no", ["no", "no"], (0, "0/2 complete\n", "")),
    ("AC-03 invalid", ["maybe"], (2, "", "Provide one or more yes/no answers.\n")),
    ("AC-03 empty", [], (2, "", "Provide one or more yes/no answers.\n")),
]
suite = Element("testsuite", name="checklist", tests=str(len(cases)), skipped="0")
failures = errors = 0
for name, args, expected in cases:
    case = SubElement(suite, "testcase", name=name)
    try:
        result = subprocess.run([sys.executable, "-I", artifact, *args],
                                capture_output=True, text=True, timeout=10, check=False)
    except (OSError, subprocess.TimeoutExpired) as error:
        errors += 1
        SubElement(case, "error").text = str(error)
        continue
    actual = (result.returncode, result.stdout, result.stderr)
    print(f"{name}: {'pass' if actual == expected else 'fail'}")
    if actual != expected:
        failures += 1
        SubElement(case, "failure").text = f"Expected {expected!r}. Observed {actual!r}."
suite.set("failures", str(failures))
suite.set("errors", str(errors))
ElementTree(suite).write(report, encoding="utf-8", xml_declaration=True)
raise SystemExit(bool(failures or errors))
