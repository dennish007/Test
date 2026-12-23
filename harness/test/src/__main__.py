import sys

answers = sys.argv[1:]
if not answers or any(answer not in {"yes", "no"} for answer in answers):
    print("Provide one or more yes/no answers.", file=sys.stderr)
    raise SystemExit(2)
print(f"{answers.count('yes')}/{len(answers)} complete")
