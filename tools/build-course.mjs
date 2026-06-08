#!/usr/bin/env node
//
// Build the course bundle.
//
//   • Walks /course/exercises/<id>/ folders.
//   • Parses meta.yaml + reads prompt.md, starter.py, solution.py,
//     visible_tests.py, hidden_tests.py, optional hints.md and
//     preflight.py.
//   • Resolves {{book:X.Y}} placeholders in prompts to the verbatim
//     book prose by parsing /chapters/*.qmd.
//   • Validates each exercise by running its reference solution + tests
//     against Pyodide. The build fails if a reference doesn't pass.
//   • Emits /web/src/data/course-bundle.json.
//
// Usage:
//   node scripts/build-course.mjs              # build full bundle, validate all
//   node scripts/build-course.mjs --only ID    # validate only ID, no bundle write
//   node scripts/build-course.mjs --skip-validate   # skip Pyodide validation (fast)
//

import fs from "node:fs";
import path from "node:path";
import yaml from "js-yaml";
import { loadPyodide } from "pyodide";

const ROOT = path.resolve(import.meta.dirname, "..");   // companion root (tools/ is one level deep)
const COURSE_DIR = ROOT;                                 // exercises live at <root>/exercises
const EXERCISES_DIR = path.join(COURSE_DIR, "exercises");
const CHAPTERS_DIR = path.join(ROOT, "chapters");
const BUNDLE_OUT = path.join(ROOT, "course-bundle.json");
const COURSE_ASSERT_SRC = fs.readFileSync(
  path.join(import.meta.dirname, "course_assert.py"),
  "utf8",
);

// ── arg parsing ─────────────────────────────────────────────────────────────
const args = process.argv.slice(2);
const onlyIdx = args.indexOf("--only");
const onlyId = onlyIdx >= 0 ? args[onlyIdx + 1] : null;
const skipValidate = args.includes("--skip-validate");

// ── helpers ─────────────────────────────────────────────────────────────────

const TRACKS = new Set(["warmup", "core", "stretch", "capstone"]);

const CHAPTER_TITLE_OVERRIDES = {
  // Pretty titles for the hub. Keep in sync with the .qmd front matter.
  1: "Python Setup for Petroleum Engineering",
  2: "Python Essentials",
  3: "Data Structures",
  4: "NumPy & Pandas",
  5: "Data Visualization & Plotting",
  6: "Petroleum Data Sources",
  7: "Well Log Analysis",
  8: "PVT Correlations",
  9: "Decline Curve Analysis",
  10: "Material Balance",
  11: "Reservoir Simulation",
  12: "Nodal Analysis",
  13: "Production Optimization",
  14: "Drilling Analytics",
  15: "Gas Engineering",
  16: "ML Fundamentals",
  17: "Supervised Learning",
  18: "Unsupervised Learning",
  19: "Real-World Projects",
  20: "Dashboards & Apps",
  21: "Cloud Deployment",
  22: "Career Next Steps",
};

function readIfExists(p) {
  return fs.existsSync(p) ? fs.readFileSync(p, "utf8") : null;
}

function parseHints(hintsMd) {
  if (!hintsMd) return [];
  // Each `## Hint N` heading begins one hint. Anything before the first
  // ## is preamble and ignored.
  const out = [];
  const lines = hintsMd.split("\n");
  let buf = null;
  let cost = 0;
  for (const line of lines) {
    const m = line.match(/^##\s+Hint(?:\s+(\d+))?\b(.*)$/i);
    if (m) {
      if (buf !== null) out.push({ reveal: buf.trim(), cost });
      buf = "";
      // optional cost via "## Hint 2 (cost=2)"
      const costMatch = m[2].match(/cost\s*=\s*(\d+)/i);
      cost = costMatch ? Number(costMatch[1]) : 0;
      continue;
    }
    if (buf !== null) buf += line + "\n";
  }
  if (buf !== null) out.push({ reveal: buf.trim(), cost });
  return out.filter((h) => h.reveal.length > 0);
}

/** Extract a single `## Exercise X.Y - Title` block body from a .qmd. */
function loadBookExercise(slug, number) {
  const qmdPath = path.join(CHAPTERS_DIR, `${slug}.qmd`);
  if (!fs.existsSync(qmdPath)) return null;
  const src = fs.readFileSync(qmdPath, "utf8");
  // Match the heading and capture until the next heading or :::
  const re = new RegExp(
    String.raw`^##\s+Exercise\s+${number.replace(".", "\\.")}\b[^\n]*\n([\s\S]*?)(?=^##\s|^:::\s*$)`,
    "m",
  );
  const m = src.match(re);
  if (!m) return null;
  return m[1].trim();
}

function resolveBookTransclusions(prompt) {
  return prompt.replace(/\{\{book:([^}]+)\}\}/g, (_, ref) => {
    // `ref` is e.g. "1.2" - find the chapter slug by the leading number.
    const chapter = Number(ref.split(".")[0]);
    const slug = findSlugForChapter(chapter);
    if (!slug) return `[unresolved book reference: ${ref}]`;
    const body = loadBookExercise(slug, ref);
    return body || `[exercise ${ref} not found in ${slug}]`;
  });
}

function findSlugForChapter(chapter) {
  const padded = String(chapter).padStart(2, "0");
  if (!fs.existsSync(CHAPTERS_DIR)) return null;   // companion has no chapters/ (transclusions pre-resolved)
  const files = fs.readdirSync(CHAPTERS_DIR);
  const f = files.find((f) => f.startsWith(`${padded}-`) && f.endsWith(".qmd"));
  return f ? f.replace(/\.qmd$/, "") : null;
}

// ── load one exercise from disk ─────────────────────────────────────────────

function loadExercise(id) {
  const dir = path.join(EXERCISES_DIR, id);
  if (!fs.existsSync(dir)) {
    throw new Error(`Exercise folder not found: ${dir}`);
  }

  const metaRaw = readIfExists(path.join(dir, "meta.yaml"));
  if (!metaRaw) throw new Error(`${id}: missing meta.yaml`);
  const meta = yaml.load(metaRaw) || {};

  const prompt = readIfExists(path.join(dir, "prompt.md")) ?? "";
  const starter = readIfExists(path.join(dir, "starter.py")) ?? "";
  const solution = readIfExists(path.join(dir, "solution.py")) ?? "";
  const visibleTests = readIfExists(path.join(dir, "visible_tests.py")) ?? "";
  const hiddenTests = readIfExists(path.join(dir, "hidden_tests.py")) ?? "";
  const preflight = readIfExists(path.join(dir, "preflight.py"));
  const hintsMd = readIfExists(path.join(dir, "hints.md"));
  const hints = parseHints(hintsMd);

  const bookRef = meta.bookRef && meta.bookRef.chapter
    ? {
        chapter: Number(meta.bookRef.chapter),
        number: String(meta.bookRef.number),
        slug: String(meta.bookRef.slug || findSlugForChapter(meta.bookRef.chapter) || ""),
      }
    : undefined;

  const chapter = bookRef
    ? bookRef.chapter
    : meta.chapter != null
    ? Number(meta.chapter)
    : null;

  if (chapter == null) {
    throw new Error(`${id}: must set either bookRef or chapter in meta.yaml`);
  }

  const chapterTitle = CHAPTER_TITLE_OVERRIDES[chapter] || `Chapter ${chapter}`;

  if (!meta.title) throw new Error(`${id}: meta.yaml missing title`);
  const track = meta.track || "core";
  if (!TRACKS.has(track)) throw new Error(`${id}: invalid track ${track}`);
  const difficulty = Number(meta.difficulty);
  if (![1, 2, 3].includes(difficulty)) {
    throw new Error(`${id}: invalid difficulty ${meta.difficulty}`);
  }

  const promptResolved = resolveBookTransclusions(prompt).trim();

  return {
    id,
    bookRef,
    title: String(meta.title),
    chapter,
    chapterTitle,
    track,
    difficulty,
    tags: Array.isArray(meta.tags) ? meta.tags.map(String) : [],
    prerequisites: Array.isArray(meta.prerequisites)
      ? meta.prerequisites.map(String)
      : [],
    estimatedMinutes: Number(meta.estimatedMinutes) || 10,
    prompt: promptResolved,
    starter,
    solution,
    hints,
    visibleTests,
    hiddenTests,
    preflight: preflight ?? undefined,
    fixtures: Array.isArray(meta.fixtures) ? meta.fixtures : undefined,
    tolerance: meta.tolerance && (meta.tolerance.abs || meta.tolerance.rel)
      ? {
          abs: meta.tolerance.abs ? Number(meta.tolerance.abs) : undefined,
          rel: meta.tolerance.rel ? Number(meta.tolerance.rel) : undefined,
        }
      : undefined,
    timeLimitSec: meta.timeLimitSec ? Number(meta.timeLimitSec) : 10,
  };
}

function listExerciseIds() {
  if (!fs.existsSync(EXERCISES_DIR)) return [];
  return fs
    .readdirSync(EXERCISES_DIR)
    .filter((name) => !name.startsWith("_") && !name.startsWith("."))
    .filter((name) => fs.statSync(path.join(EXERCISES_DIR, name)).isDirectory())
    .sort();
}

// ── Pyodide validator ───────────────────────────────────────────────────────

// Pyodide-built-in packages: install via py.loadPackage(...).
const BUILTIN_PACKAGES = {
  numpy: "numpy",
  pandas: "pandas",
  matplotlib: "matplotlib",
  scipy: "scipy",
  sklearn: "scikit-learn",
  sympy: "sympy",
  statsmodels: "statsmodels",
};

// Pure-Python or PyPI-only packages: install via micropip.
const MICROPIP_PACKAGES = {
  seaborn: "seaborn",
  lasio: "lasio",
};

function detectPackages(...sources) {
  const text = sources.filter(Boolean).join("\n");
  const builtin = new Set();
  const micropip = new Set();
  for (const [importName, pkgName] of Object.entries(BUILTIN_PACKAGES)) {
    const re = new RegExp(`^\\s*(?:from|import)\\s+${importName}\\b`, "m");
    if (re.test(text)) builtin.add(pkgName);
  }
  for (const [importName, pkgName] of Object.entries(MICROPIP_PACKAGES)) {
    const re = new RegExp(`^\\s*(?:from|import)\\s+${importName}\\b`, "m");
    if (re.test(text)) micropip.add(pkgName);
  }
  return { builtin: [...builtin], micropip: [...micropip] };
}

let pyodide = null;
const loadedPackages = new Set();
let micropipReady = false;

async function getPyodide() {
  if (pyodide) return pyodide;
  process.stdout.write("Loading Pyodide…");
  pyodide = await loadPyodide({ stdout: () => {}, stderr: () => {} });
  console.log(" ready.");
  return pyodide;
}

async function ensurePackages({ builtin, micropip }) {
  const py = await getPyodide();
  const builtinNew = builtin.filter((p) => !loadedPackages.has(p));
  if (builtinNew.length > 0) {
    await py.loadPackage(builtinNew);
    for (const p of builtinNew) loadedPackages.add(p);
  }
  if (micropip.length > 0) {
    if (!micropipReady) {
      await py.loadPackage("micropip");
      micropipReady = true;
    }
    const newPkgs = micropip.filter((p) => !loadedPackages.has(p));
    if (newPkgs.length > 0) {
      const tool = py.pyimport("micropip");
      for (const pkg of newPkgs) {
        await tool.install(pkg);
        loadedPackages.add(pkg);
      }
    }
  }
}

async function validate(ex) {
  const packages = detectPackages(
    ex.preflight,
    ex.solution,
    ex.visibleTests,
    ex.hiddenTests,
  );
  await ensurePackages(packages);
  const py = await getPyodide();

  // Pass each piece into Python globals to avoid quoting headaches.
  py.globals.set("__course_assert", COURSE_ASSERT_SRC);
  py.globals.set("__preflight", ex.preflight || "");
  py.globals.set("__solution", ex.solution);
  py.globals.set("__visible", ex.visibleTests);
  py.globals.set("__hidden", ex.hiddenTests);
  py.globals.set("__fixtures_json", JSON.stringify(ex.fixtures || []));
  py.globals.set("__id", ex.id);

  const harness = `
import json, sys, traceback

# Build a fresh namespace per exercise so state never leaks across runs.
ns = {"__name__": "__exercise__"}

# 1. Inject the course_assert helper module by exec'ing its source into ns,
#    so expect/expect_true/expect_raises/CheckFailed are available globally.
exec(__course_assert, ns)

# 2. Inject FIXTURES.
ns["FIXTURES"] = json.loads(__fixtures_json)

# 3. Suppress matplotlib AGG warnings + monkey-patch plt.show to a no-op.
import warnings
warnings.simplefilter("ignore")
try:
    import matplotlib
    matplotlib.use("AGG")
    import matplotlib.pyplot as _plt
    _plt.show = lambda *a, **k: None
except Exception:
    pass

phase, error_text = None, None
try:
    if __preflight.strip():
        phase = "preflight"
        exec(__preflight, ns)
    phase = "solution"
    exec(__solution, ns)
    if __visible.strip():
        phase = "visible_tests"
        exec(__visible, ns)
    if __hidden.strip():
        phase = "hidden_tests"
        exec(__hidden, ns)
    phase = None
except Exception as e:
    error_text = traceback.format_exc()

(phase, error_text)
`;

  const result = await py.runPythonAsync(harness);
  const phase = result.get(0);
  const errorText = result.get(1);
  result.destroy();

  if (errorText) {
    return { ok: false, phase, errorText };
  }
  return { ok: true };
}

// ── main ────────────────────────────────────────────────────────────────────

async function main() {
  const ids = onlyId ? [onlyId] : listExerciseIds();
  if (ids.length === 0) {
    console.log("No exercises found in course/exercises/. Skipping bundle.");
    writeEmptyBundle();
    return;
  }

  console.log(`Found ${ids.length} exercise${ids.length === 1 ? "" : "s"}.`);

  const exercises = [];
  for (const id of ids) {
    const ex = loadExercise(id);
    exercises.push(ex);
  }

  // Sort: by chapter, then by book number (when present), then by id.
  exercises.sort((a, b) => {
    if (a.chapter !== b.chapter) return a.chapter - b.chapter;
    const an = a.bookRef ? parseFloat(a.bookRef.number) : 999;
    const bn = b.bookRef ? parseFloat(b.bookRef.number) : 999;
    if (an !== bn) return an - bn;
    return a.id.localeCompare(b.id);
  });

  if (skipValidate) {
    console.log("Skipping validation (--skip-validate).");
  } else {
    const failures = [];
    for (const ex of exercises) {
      process.stdout.write(`  ${ex.id} … `);
      try {
        const res = await validate(ex);
        if (res.ok) {
          console.log("✓");
        } else {
          console.log(`✗  (${res.phase})`);
          console.log(res.errorText.split("\n").map((l) => "      " + l).join("\n"));
          failures.push({ id: ex.id, phase: res.phase, errorText: res.errorText });
        }
      } catch (e) {
        console.log(`✗  (loader)`);
        console.log("      " + (e.stack || e.message));
        failures.push({ id: ex.id, phase: "loader", errorText: String(e) });
      }
    }
    if (failures.length > 0) {
      console.error(
        `\n${failures.length} exercise${failures.length === 1 ? "" : "s"} failed validation.`,
      );
      process.exit(1);
    }
  }

  if (onlyId) {
    console.log(`Validated ${onlyId}. Bundle not written (--only).`);
    return;
  }

  const bundle = {
    version: 1,
    builtAt: new Date().toISOString(),
    validatedCount: skipValidate ? 0 : exercises.length,
    courseAssertSrc: COURSE_ASSERT_SRC,
    exercises,
  };
  fs.mkdirSync(path.dirname(BUNDLE_OUT), { recursive: true });
  fs.writeFileSync(BUNDLE_OUT, JSON.stringify(bundle, null, 2) + "\n");
  console.log(`\nWrote ${BUNDLE_OUT} (${exercises.length} exercises).`);
}

function writeEmptyBundle() {
  const bundle = {
    version: 1,
    builtAt: new Date().toISOString(),
    validatedCount: 0,
    courseAssertSrc: COURSE_ASSERT_SRC,
    exercises: [],
  };
  fs.mkdirSync(path.dirname(BUNDLE_OUT), { recursive: true });
  fs.writeFileSync(BUNDLE_OUT, JSON.stringify(bundle, null, 2) + "\n");
  console.log(`Wrote empty bundle ${BUNDLE_OUT}.`);
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
