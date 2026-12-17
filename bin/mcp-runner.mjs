import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import { createMcpHandler, listScopes, loadCatalog, normalizeScopes } from "../src/mcp-core.mjs";

function parseCliArgs(argv, envScope) {
  let scope = envScope || "all";
  let showHelp = false;
  let showScopes = false;
  let printConfig = false;

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--help" || arg === "-h") {
      showHelp = true;
    } else if (arg === "--list-scopes") {
      showScopes = true;
    } else if (arg === "--print-mcp-config") {
      printConfig = true;
    } else if (arg === "--scope" || arg === "--scopes") {
      if (i + 1 >= argv.length) {
        throw new Error(`Missing value after ${arg}`);
      }
      scope = argv[++i];
    } else if (arg.startsWith("--scope=")) {
      scope = arg.slice("--scope=".length);
    } else if (arg.startsWith("--scopes=")) {
      scope = arg.slice("--scopes=".length);
    } else {
      throw new Error(`Unknown CLI argument: ${arg}`);
    }
  }
  return { scope, showHelp, showScopes, printConfig };
}

export function runMcpCli(packRoot, defaultScope = "all") {
  let parsed;
  try {
    const envScope = defaultScope !== "all" ? defaultScope : process.env.DEV_DBS_MCP_SCOPE;
    parsed = parseCliArgs(process.argv.slice(2), envScope);
    if (defaultScope !== "all" && parsed.scope === "all") {
      parsed.scope = defaultScope;
    }
  } catch (err) {
    process.stderr.write(`${err instanceof Error ? err.message : String(err)}\n`);
    process.exit(2);
  }

  if (parsed.showScopes) {
    process.stdout.write(`${JSON.stringify({ scopes: listScopes(packRoot) }, null, 2)}\n`);
    process.exit(0);
  }

  let activeScopes;
  try {
    activeScopes = normalizeScopes(packRoot, parsed.scope);
  } catch (err) {
    process.stderr.write(`${err instanceof Error ? err.message : String(err)}\n`);
    process.exit(2);
  }

  const scopeLabel = activeScopes ? activeScopes.join(",") : "all";
  if (parsed.printConfig) {
    const serverKey = activeScopes ? `dev-dbs-skills-${activeScopes.join("+")}` : "dev-dbs-skills";
    const entry = activeScopes && activeScopes.length === 1
      ? {
          command: "node",
          args: [path.join(packRoot, "bin", "mcp-server.mjs"), "--scope", activeScopes[0]],
        }
      : {
          command: "node",
          args: activeScopes
            ? [path.join(packRoot, "bin", "mcp-server.mjs"), "--scope", scopeLabel]
            : [path.join(packRoot, "bin", "mcp-server.mjs")],
        };
    process.stdout.write(`${JSON.stringify({ mcpServers: { [serverKey]: entry } }, null, 2)}\n`);
    process.exit(0);
  }

  if (parsed.showHelp) {
    const skillCount = loadCatalog(packRoot, { scopes: activeScopes }).length;
    const scopes = listScopes(packRoot).map((s) => `${s.scope} (${s.count})`).join(", ");
    process.stderr.write(
      "Dev.-DBs-Skills MCP server (stdio JSON-RPC 2.0)\n" +
        "Usage: dev-dbs-skills [--scope <NN-scope[,NN-scope]|all>] [--list-scopes] [--print-mcp-config]\n" +
        `Active scope: ${scopeLabel} (${skillCount} skills)\n` +
        `Available scopes: ${scopes || "none"}\n` +
        "Tools: list_skills, search_skills, get_skill, read_skill_file, install_skills, check_installed_skills\n" +
        "Resources: skill://index.json, skill://<name>/<path>\n" +
        `Prompts: ${skillCount} active skills exposed as MCP prompts\n`,
    );
    process.exit(0);
  }

  const handleMessage = createMcpHandler(packRoot, { scope: parsed.scope });
  let watcherStarted = false;

  function startSkillsWatcher() {
    if (watcherStarted) return;
    watcherStarted = true;
    const watchTargets = activeScopes
      ? activeScopes.map((s) => path.join(packRoot, "skills", s))
      : [path.join(packRoot, "skills")];
    let timer = null;
    const notifyChanged = () => {
      for (const method of ["notifications/resources/list_changed", "notifications/prompts/list_changed"]) {
        process.stdout.write(`${JSON.stringify({ jsonrpc: "2.0", method })}\n`);
      }
    };
    for (const dir of watchTargets) {
      if (!fs.existsSync(dir)) continue;
      try {
        const watcher = fs.watch(dir, { recursive: true, persistent: false }, () => {
          clearTimeout(timer);
          timer = setTimeout(notifyChanged, 750);
        });
        watcher.on("error", () => {});
      } catch {
        // Recursive watching is not available everywhere; tool calls still read fresh data from disk.
      }
    }
  }

  const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
  let pending = Promise.resolve();

  async function processLine(line) {
    const trimmed = line.trim();
    if (!trimmed) return;
    let msg;
    try {
      msg = JSON.parse(trimmed);
    } catch (err) {
      const parseErr = {
        jsonrpc: "2.0",
        id: null,
        error: { code: -32700, message: `Parse error: ${err instanceof Error ? err.message : String(err)}` },
      };
      process.stdout.write(`${JSON.stringify(parseErr)}\n`);
      return;
    }
    if (msg && msg.method === "notifications/initialized") startSkillsWatcher();
    const response = await handleMessage(msg);
    if (response !== null) {
      process.stdout.write(`${JSON.stringify(response)}\n`);
    }
  }

  rl.on("line", (line) => {
    pending = pending.then(() => processLine(line)).catch((err) => {
      process.stderr.write(`[dev-dbs-skills-mcp] unexpected error: ${err instanceof Error ? err.stack || err.message : String(err)}\n`);
    });
  });

  rl.on("close", () => {
    pending.then(() => process.exit(0));
  });
}
