# Harness pipeline demo

Run from this directory:

```sh
demo_out=$(mktemp -d)
python3 -I -m zipapp src -o "$demo_out/checklist.pyz"
python3 -I verify.py "$demo_out/checklist.pyz" "$demo_out/junit.xml"
```

For a hosted demo, copy workflow.yml to .github/workflows/harness-demo.yml in a GitHub test repository, with this fixture under harness/test/. Create a feature requirement and linked story, then open a PR. The build job produces the checklist archive; the test job uses the build artifact ID, verifies source/run identity and digest, executes the archive and uploads JUnit. The demo criteria cover mixed, all-no, invalid and missing answers.
