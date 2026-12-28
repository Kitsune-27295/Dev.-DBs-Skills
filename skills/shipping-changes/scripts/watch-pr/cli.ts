import { setTimeout as delay } from "node:timers/promises";
import { parseArgs as parseNodeArgs } from "node:util";
import {
  GhGitHubReader,
  WatcherQueryError,
  discoverStack,
  resolveContext,
} from "./github.ts";
import {
  runQueued,
  runSimple,
  statusQueryVerdict,
  verdictFactory,
  type WatchClock,
} from "./policy.ts";
import { renderJson, renderPretty } from "./render.ts";
import type * as T from "./types.ts";
import { nonEmpty, parsePrNumber } from "./types.ts";
export interface CliOptions {
  readonly owner: string | null;
  readonly repo: string | null;
  readonly pr: T.PrNumber | null;
  readonly mode: T.WatchMode;
  readonly stackPrs: readonly T.PrNumber[];
  readonly statusOnly: boolean;
  readonly pretty: boolean;
  readonly polling: T.PollingOptions;
}
class UsageError extends Error {}
function positiveNumber(value: string): number {
  const parsed = Number(value);
  if (!Number.isFinite(parsed) || parsed <= 0)
    throw new UsageError("must be greater than zero");
  return parsed;
}
function nonNegativeNumber(value: string): number {
  const parsed = Number(value);
  if (!Number.isFinite(parsed) || parsed < 0)
    throw new UsageError("must be zero or greater");
  return parsed;
}
function positiveInteger(value: string): number {
  const parsed = Number(value);
  if (!Number.isInteger(parsed) || parsed <= 0)
    throw new UsageError("must be a positive integer");
  return parsed;
}
function prNumber(value: string): T.PrNumber {
  try {
    return parsePrNumber(Number(value.replace(/^#/, "")));
  } catch {
    throw new UsageError("must be a positive integer");
  }
}
function stackPrList(value: string): T.NonEmpty<T.PrNumber> {
  const numbers = value.split(",").map((part) => prNumber(part.trim()));
  if (new Set(numbers).size !== numbers.length)
    throw new UsageError("contains a duplicate PR");
  const parsed = nonEmpty(numbers);
  if (parsed === null) throw new UsageError("cannot be empty");
  return parsed;
}
const HELP = `Usage: watch-pr [options]

Watch one pull request, a connected stack, or an immutable queued stack. Read-only.
JSON (NDJSON while polling) is the default; --pretty renders human text.

  --owner <owner>             GitHub repository owner
  --repo <repo>               GitHub repository name
  --pr <number>               pull request number
  --stack                     watch the connected open stack
  --queued-stack              watch the captured stack until all PRs merge
  --stack-prs <n,...>         frozen bottom-to-top queue (queued mode only)
  --interval <seconds>        poll interval (60)
  --sweep-interval <seconds>  whole-stack sweep interval (300)
  --timeout <seconds>         deadline; 0 disables it (0)
  --max-query-errors <count>  consecutive query-error budget (5)
  --status-only               print one status table and exit 0
  --allow-draft               do not treat a draft as a merge gate
  --pretty                    render human text instead of JSON
  --help                      show this help
`;
const FLAG = { type: "boolean", default: false } as const;
const VALUE = { type: "string" } as const;
function readOptions(argv: readonly string[]) {
  return parseNodeArgs({
    args: [...argv],
    strict: true,
    allowPositionals: false,
    options: {
      owner: VALUE,
      repo: VALUE,
      pr: VALUE,
      stack: FLAG,
      "queued-stack": FLAG,
      "stack-prs": VALUE,
      interval: VALUE,
      "sweep-interval": VALUE,
      timeout: VALUE,
      "max-query-errors": VALUE,
      "status-only": FLAG,
      "allow-draft": FLAG,
      pretty: FLAG,
      help: FLAG,
    },
  }).values;
}
export function parseArgs(argv: readonly string[]): CliOptions | null {
  const raw = readOptions(argv);
  if (raw.help) return null;
  const read = <V>(
    name: string,
    value: string | undefined,
    parse: (value: string) => V,
    fallback: V
  ): V => {
    if (value === undefined) return fallback;
    try {
      return parse(value);
    } catch (error) {
      if (!(error instanceof UsageError)) throw error;
      throw new UsageError(`--${name} ${error.message}`);
    }
  };
  const queued = raw["queued-stack"] === true;
  if (raw.stack && queued)
    throw new UsageError("--stack cannot be used with --queued-stack");
  if (raw["stack-prs"] !== undefined && !queued)
    throw new UsageError("--stack-prs requires --queued-stack");
  return {
    owner: raw.owner ?? null,
    repo: raw.repo ?? null,
    pr: read<T.PrNumber | null>("pr", raw.pr, prNumber, null),
    mode: queued ? "queued-stack" : raw.stack ? "stack" : "single",
    stackPrs: read<readonly T.PrNumber[]>(
      "stack-prs",
      raw["stack-prs"],
      stackPrList,
      []
    ),
    statusOnly: raw["status-only"] === true,
    pretty: raw.pretty === true,
    polling: {
      interval: read("interval", raw.interval, positiveNumber, 60),
      sweepInterval: read(
        "sweep-interval",
        raw["sweep-interval"],
        positiveNumber,
        300
      ),
      timeout: read("timeout", raw.timeout, nonNegativeNumber, 0),
      maxQueryErrors: read(
        "max-query-errors",
        raw["max-query-errors"],
        positiveInteger,
        5
      ),
      allowDraft: raw["allow-draft"] === true,
    },
  };
}
export interface CliRuntime {
  readonly reader: T.GitHubReader;
  readonly clock: WatchClock;
  readonly stdout: (value: string) => void;
  readonly stderr: (value: string) => void;
}
function realRuntime(): CliRuntime {
  return {
    reader: new GhGitHubReader(),
    clock: {
      now: () => performance.now() / 1_000,
      observedAt: () => new Date().toISOString(),
      sleep: async (seconds) => {
        await delay(seconds * 1_000);
      },
    },
    stdout: (value) => process.stdout.write(value),
    stderr: (value) => process.stderr.write(value),
  };
}
export async function main(
  argv: readonly string[],
  runtime: CliRuntime = realRuntime()
): Promise<number> {
  let options: CliOptions | null;
  try {
    options = parseArgs(argv);
  } catch (error) {
    if (!(error instanceof Error)) throw error;
    runtime.stderr(`error: ${error.message}\n`);
    return 64;
  }
  if (options === null) {
    runtime.stdout(HELP);
    return 0;
  }
  const render = options.pretty ? renderPretty : renderJson;
  const emit = (verdict: T.ProgressVerdict): void =>
    runtime.stdout(render(verdict));
  let contexts: T.NonEmpty<T.PrContext>;
  try {
    const seed = await resolveContext({
      reader: runtime.reader,
      owner: options.owner,
      repo: options.repo,
      pr: options.pr ?? options.stackPrs[0] ?? null,
    });
    contexts =
      nonEmpty(options.stackPrs.map((number) => ({ ...seed, number }))) ??
      (options.mode === "single"
        ? [seed]
        : await discoverStack(runtime.reader, seed));
  } catch (error) {
    if (!(error instanceof WatcherQueryError)) throw error;
    const verdict = statusQueryVerdict(
      verdictFactory(runtime.clock, options.mode),
      1,
      error.failure
    );
    runtime.stdout(render(verdict));
    return verdict.exitCode;
  }
  const dependencies = { reader: runtime.reader, clock: runtime.clock, emit };
  const verdict =
    options.mode === "queued-stack" && !options.statusOnly
      ? await runQueued({ dependencies, contexts, options: options.polling })
      : await runSimple({
          dependencies,
          contexts,
          mode: options.mode,
          statusOnly: options.statusOnly,
          options: options.polling,
        });
  runtime.stdout(render(verdict));
  return verdict.exitCode;
}
