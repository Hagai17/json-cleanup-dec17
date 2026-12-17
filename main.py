import os

ENTRY = """// JSON cleanup: keep the first record for each id, sort by numeric id,
// and print the surviving records with every field preserved.
const chunks = [];
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const input = chunks.join("").trim();
  const records = input ? JSON.parse(input) : [];

  // One pass: the first record seen for an id wins; later duplicates drop.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }

  // Relational comparison sorts negatives and large safe integers
  // numerically, with no subtraction overflow to reason about.
  const cleaned = [...firstById.values()].sort(
    (a, b) => (a.id > b.id) - (a.id < b.id)
  );
  process.stdout.write(JSON.stringify(cleaned));
});
"""


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
