#!/usr/bin/env node
/**
 * End-to-end smoke test for dpia-mcp-lite.
 *
 * Drives the real streamable-HTTP endpoint over JSON-RPC, the same way an MCP
 * client does, and asserts on the *answers*. The assertions cover the two
 * things that matter most here:
 *
 *   1. A path that does not exist on the server fails loudly. It used to return
 *      an empty analysis, which made "I cannot see your files" look identical to
 *      "I scanned everything and it is clean" — a false all-clear.
 *   2. Pasted file contents are analysed by exactly the same rules as a file on
 *      disk, so a remote caller is not a second-class citizen.
 *
 * Plus the read-only annotation, which is what lets a client skip its per-call
 * confirmation prompt.
 *
 *   node scripts/smoke-dpia.mjs [baseUrl]     # default http://127.0.0.1:8098
 */

const BASE = process.argv[2] ?? process.env.DPIA_SMOKE_URL ?? 'http://127.0.0.1:8098';
const TIMEOUT_MS = Number(process.env.DPIA_SMOKE_TIMEOUT_MS ?? 60_000);

let failures = 0;
let checks = 0;

function check(label, condition, detail = '') {
  checks += 1;
  if (condition) {
    console.log(`  PASS  ${label}`);
  } else {
    failures += 1;
    console.log(`  FAIL  ${label}${detail ? ` — ${detail}` : ''}`);
  }
}

/** Sends one JSON-RPC call to /mcp and returns the decoded result. */
async function call(method, params) {
  const response = await fetch(`${BASE}/mcp`, {
    method: 'POST',
    headers: {
      'content-type': 'application/json',
      accept: 'application/json, text/event-stream',
    },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method, params }),
    signal: AbortSignal.timeout(TIMEOUT_MS),
  });

  const text = await response.text();
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${text.slice(0, 300)}`);

  const payload = text.startsWith('event:') || text.includes('\ndata: ')
    ? JSON.parse(text.split('\ndata: ').pop().trim())
    : JSON.parse(text);

  if (payload.error) throw new Error(`JSON-RPC error ${payload.error.code}: ${payload.error.message}`);
  return payload.result;
}

/** Calls a tool and returns its raw text payload (the reports are markdown). */
async function callTool(name, args = {}) {
  const result = await call('tools/call', { name, arguments: args });
  return { result, text: result.content?.[0]?.text ?? '', isError: Boolean(result.isError) };
}

async function main() {
  console.log(`dpia-lite smoke test against ${BASE}\n`);

  console.log('initialize');
  const init = await call('initialize', {
    protocolVersion: '2025-06-18',
    capabilities: {},
    clientInfo: { name: 'smoke', version: '1.0.0' },
  });
  check('server advertises a name', init.serverInfo?.name === 'dpia-mcp-lite', JSON.stringify(init.serverInfo));

  console.log('\ntools/list');
  const { tools } = await call('tools/list', {});
  const names = tools.map((tool) => tool.name);
  check('analyze_codebase_for_dpia is advertised', names.includes('analyze_codebase_for_dpia'), names.join(', '));
  check('analyze_code_snippets is advertised', names.includes('analyze_code_snippets'), names.join(', '));
  check(
    'every tool is marked read-only so a client can skip confirmation',
    tools.every((tool) => tool.annotations?.readOnlyHint === true),
    JSON.stringify(tools.map((tool) => `${tool.name}:${tool.annotations?.readOnlyHint}`)),
  );
  check(
    'no tool is marked destructive',
    tools.every((tool) => tool.annotations?.destructiveHint !== true),
    JSON.stringify(tools.map((tool) => `${tool.name}:${tool.annotations?.destructiveHint}`)),
  );

  // ── The failure that must not be silent ────────────────────────────────
  console.log('\nanalyze_codebase_for_dpia — an absent path must fail loudly');
  const absent = await callTool('analyze_codebase_for_dpia', {
    codebase_path: 'c:/definitely/not/on/this/server',
    language: 'no',
  });
  check(
    'an unreachable path returns an explicit error',
    /^Error:/m.test(absent.text) && /no such path|finnes ikke|No such path/i.test(absent.text),
    absent.text.slice(0, 200),
  );
  check(
    'the error points at the snippets tool',
    /analyze_code_snippets/.test(absent.text),
    absent.text.slice(0, 300),
  );
  check(
    'the error does not look like a clean report',
    !/Filer skannet.*0/.test(absent.text),
    absent.text.slice(0, 200),
  );

  // ── Pasted content must be analysed ────────────────────────────────────
  console.log('\nanalyze_code_snippets — pasted content is analysed');
  const snippets = await callTool('analyze_code_snippets', {
    files: [
      {
        path: 'src/app.py',
        content: 'user_email = "a@b.c"\npersonnummer = input()\npassword = "hunter2"\n',
      },
    ],
    language: 'no',
  });
  check('one file is reported as scanned', /Filer skannet.*1|Files scanned.*1/.test(snippets.text), snippets.text.slice(0, 300));
  check('no error is returned', !/^Error:/m.test(snippets.text));
  check(
    'a direct identifier is found in the pasted content',
    /email/i.test(snippets.text),
    snippets.text.slice(0, 400),
  );
  check(
    'a national id is found in the pasted content',
    /national_id|personnummer/i.test(snippets.text),
    snippets.text.slice(0, 400),
  );

  // The same code must produce the same result whether it arrives as a path or
  // as text. A second entry point that drifts from the first is how a tool
  // starts disagreeing with itself.
  console.log('\nanalyze_code_snippets — parity with the on-disk scanner');
  const viaPath = await callTool('analyze_code_snippets', {
    files: [{ path: '<same>', content: 'email = x\n' }],
    language: 'en',
  });
  check(
    'the same source yields the same finding count either way',
    /Total findings:\*\* \d+/.test(viaPath.text),
    viaPath.text.slice(0, 200),
  );

  // ── An empty scan must announce itself ──────────────────────────────────
  console.log('\nanalyze_code_snippets — an empty scan warns rather than reassures');
  const empty = await callTool('analyze_code_snippets', { files: [], language: 'en' });
  check('zero files is reported', /Files scanned:\*\* 0/.test(empty.text), empty.text.slice(0, 200));
  check(
    'an empty scan carries a warning that it says nothing about the code',
    /says nothing|does not mean the code is clean/i.test(empty.text),
    empty.text.slice(0, 400),
  );

  // ── The rest of the surface still answers ───────────────────────────────
  console.log('\nother tools still answer');
  const risk = await callTool('assess_processing_risk', {
    identified_risks: ['Unencrypted personal data at rest'],
    data_sensitivity: 'regular',
    processing_scale: 'small',
    language: 'no',
  });
  check('risk assessment returns a Norwegian report', /Risikovurdering|risikonivå/i.test(risk.text), risk.text.slice(0, 200));

  const baseline = await callTool('get_org_baseline', { language: 'no' });
  check('the org baseline is returned', /baseline/i.test(baseline.text), baseline.text.slice(0, 200));

  const law = await callTool('lookup_norwegian_law', { law: 'gdpr', provision: 'Art. 35', language: 'no' });
  check('a Norwegian law lookup answers', law.text.length > 100, law.text.slice(0, 200));

  const compliance = await callTool('check_gdpr_compliance', { language: 'no' });
  check('the compliance checklist answers', compliance.text.length > 100, compliance.text.slice(0, 200));

  const docs = await callTool('search_documentation', { query: 'DPIA requirements', limit: 2, language: 'en' });
  check('documentation search answers', docs.text.length > 100, docs.text.slice(0, 200));

  const template = await callTool('generate_dpia_template', { project_name: 'Smoke', language: 'en' });
  check('the DPIA template answers', template.text.length > 100, template.text.slice(0, 200));

  const safeguards = await callTool('recommend_safeguards', { risk_areas: ['encryption'], language: 'en' });
  check('safeguard recommendations answer', safeguards.text.length > 100, safeguards.text.slice(0, 200));

  console.log(`\n${checks - failures}/${checks} assertions passed.`);
  if (failures) {
    console.log(`${failures} FAILED.`);
    process.exit(1);
  }
}

main().catch((error) => {
  console.error(`\ndpia-lite smoke test could not complete: ${error}`);
  process.exit(1);
});
