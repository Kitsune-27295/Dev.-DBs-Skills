import { spawn } from "node:child_process";
import { createInterface } from "node:readline";

export const MODERN_META = {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {},
};

/**
 * @typedef {object} Connection
 * @property {(method: string, params?: object) => Promise<any>} request
 * @property {(method: string) => void} notify
 * @property {() => void} close
 */

/**
 * Speak JSON-RPC over the stdio of a server script.
 * @param {string} script
 * @returns {Connection}
 */
export function connect(script, args = /** @type {string[]} */ ([])) {
  const child = spawn(process.execPath, [script, ...args], { stdio: ["pipe", "pipe", "inherit"] });
  const waiting = new Map();
  let nextId = 0;
  createInterface({ input: child.stdout }).on("line", (/** @type {string} */ line) => {
    const message = JSON.parse(line);
    waiting.get(message.id)?.(message);
    waiting.delete(message.id);
  });
  const send = (/** @type {object} */ message) => child.stdin.write(`${JSON.stringify(message)}\n`);
  return {
    request(/** @type {string} */ method, /** @type {object | undefined} */ params) {
      const id = ++nextId;
      return new Promise((resolve, reject) => {
        const timer = setTimeout(() => reject(new Error(`no answer to ${method} within 10s`)), 10_000);
        waiting.set(id, (/** @type {unknown} */ message) => {
          clearTimeout(timer);
          resolve(message);
        });
        send({ jsonrpc: "2.0", id, method, params });
      });
    },
    notify(/** @type {string} */ method) {
      send({ jsonrpc: "2.0", method });
    },
    close() {
      child.stdin.end();
    },
  };
}

/**
 * Legacy-era handshake.
 * @param {Connection} conn
 * @param {string} protocolVersion
 */
export async function initialize(conn, protocolVersion) {
  const response = await conn.request("initialize", {
    protocolVersion,
    capabilities: {},
    clientInfo: { name: "contract-test", version: "1.0.0" },
  });
  conn.notify("notifications/initialized");
  return response;
}
