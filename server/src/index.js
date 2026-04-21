const fs = require("node:fs");
const path = require("node:path");

const express = require("express");
const cors = require("cors");

const app = express();
app.use(cors());
app.use(express.json({ limit: "1mb" }));

const PORT = Number(process.env.PORT || 8787);
const COMMANDS_PATH = path.resolve(__dirname, "..", "..", "config", "commands.json");

function loadCommands() {
  const raw = fs.readFileSync(COMMANDS_PATH, "utf-8");
  return JSON.parse(raw);
}

function normalize(s) {
  return String(s || "")
    .toLowerCase()
    .replace(/[^a-z0-9 ]+/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function detectIntent(text, commands) {
  const t = normalize(text);
  for (const [key, def] of Object.entries(commands)) {
    for (const phrase of def.synonyms || []) {
      if (t.includes(normalize(phrase))) {
        return { matched: true, commandKey: key };
      }
    }
  }
  return { matched: false };
}

app.get("/health", (_req, res) => {
  res.json({ ok: true, service: "jarvis-server" });
});

app.post("/api/intent", (req, res) => {
  const text = req.body?.text || "";
  const commands = loadCommands();
  return res.json({ ok: true, ...detectIntent(text, commands) });
});

app.post("/api/dispatch", (_req, res) => {
  res.json({
    ok: false,
    message: "Direct dispatch is handled by pc-client in this rebuild."
  });
});

app.listen(PORT, () => {
  console.log(`[server] running on http://localhost:${PORT}`);
});
