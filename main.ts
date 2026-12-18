import { mkdirSync, writeFileSync } from "node:fs";

const line = "Prod Ate Itself (the retry queue retried the retry queue)";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", line + "\n");
