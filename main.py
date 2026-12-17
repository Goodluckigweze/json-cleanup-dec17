import os

ENTRY = """// JSON cleanup: keep the first record per id, sort survivors by id,
// and preserve every field. Reads stdin, writes one JSON array.

// Buffer stdin, decode once: linear, and safe for split UTF-8 chunks.
const chunks = [];
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(Buffer.concat(chunks).toString("utf8") || "[]");

  // One Map pass, O(n): first record wins, later duplicates are
  // dropped even when their other fields carry different data.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }

  // Compare ids numerically, never as strings: negatives and large
  // safe integers order exactly. Total O(n + k log k) for k survivors.
  const survivors = [...firstById.values()];
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(survivors));
});
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as handle:
        handle.write(ENTRY)


main()
