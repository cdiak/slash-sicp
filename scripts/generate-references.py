#!/usr/bin/env python3
"""Generate toc.json and task-index.md from sarabander SICP index."""

from __future__ import annotations

import json
import re
import urllib.request
from html import unescape
from pathlib import Path

BASE = "https://sarabander.github.io/sicp/html/"
INDEX_URL = BASE + "index.xhtml"
SKIP_FILES = {
    "UTF.xhtml",
    "Dedication.xhtml",
    "Foreword.xhtml",
    "Preface.xhtml",
    "Preface-1e.xhtml",
    "Acknowledgments.xhtml",
    "References.xhtml",
    "Exercises.xhtml",
    "Figures.xhtml",
    "Term-Index.xhtml",
    "Colophon.xhtml",
}

TITLE_FIXES = {
    "1.3.2": "Constructing Procedures Using Lambda",
    "4.3.3": "Implementing the Amb Evaluator",
}

# Anchor-first: engineering tasks each SICP section informs.
# Keys must cover every leaf and section; chapters get thematic summaries.
TASKS: dict[str, dict] = {}

def T(
    sid: str,
    *,
    concepts: list[str],
    tasks: list[str],
    triggers: list[str],
    invariants: list[str] | None = None,
    related: list[str] | None = None,
):
    TASKS[sid] = {
        "concepts": concepts,
        "tasks": tasks,
        "triggers": triggers,
        "invariants": invariants or [],
        "related": related or [],
    }


# --- Chapter 1 ---
T(
    "1",
    concepts=["procedural abstraction", "means of combination", "means of abstraction"],
    tasks=[
        "Scaffold a new module API around small named procedures before growing implementations",
        "Choose decomposition strategy so each procedure has one identifiable job",
        "Prefer building complexity via composition rather than monolithic routines",
    ],
    triggers=["greenfield module", "API design", "first decomposition pass"],
    invariants=["Every exported unit should be composable with others via clear inputs/outputs"],
    related=["1.1.8", "1.3"],
)
T(
    "1.1",
    concepts=["primitive expressions", "combinations", "naming", "environment", "substitution model"],
    tasks=[
        "Define the minimal vocabulary (primitives + combinators) for a new DSL or config language",
        "Document evaluation order before implementing an interpreter or pipeline",
        "Introduce names only after a compound expression is understood",
    ],
    triggers=["language design", "interpreter sketch", "pipeline semantics"],
    related=["1.1.3", "1.1.5"],
)
T("1.1.1", concepts=["prefix notation", "combinations", "operator/operand roles"],
    tasks=["Model function application syntax for an internal AST or CLI", "Keep evaluation rules uniform for n-ary operations"],
    triggers=["AST design", "uniform call syntax"], related=["1.1.3"])
T("1.1.2", concepts=["environment", "name binding", "incremental definition"],
    tasks=["Design configuration/state registries with explicit name→value maps", "Support REPL-style incremental development in tools"],
    triggers=["config registry", "symbol tables", "binding environments"], related=["3.2.3"])
T("1.1.3", concepts=["recursive evaluation", "applicative order", "subexpression evaluation"],
    tasks=["Specify evaluation order for nested DSL forms", "Implement eval by structurally recursing on subexpressions first"],
    triggers=["eval loop", "nested config", "recursive descent"], related=["4.1.1"])
T("1.1.4", concepts=["compound procedures", "formal parameters", "body"],
    tasks=["Define procedure boundaries with explicit parameter contracts", "Separate operator definition from use sites"],
    triggers=["function API", "procedure template"], related=["1.1.8"])
T("1.1.5", concepts=["substitution model", "applicative-order evaluation", "process vs procedure"],
    tasks=["Reason about local variable renaming when inlining or macro-expanding", "Predict stack depth from nested calls before optimizing"],
    triggers=["inlining", "macro expansion", "mental execution trace"], related=["3.2", "5.4.2"])
T("1.1.6", concepts=["predicates", "conditionals", "truth values"],
    tasks=["Design guard clauses that fail fast on invalid inputs", "Keep predicate names mirror domain questions"],
    triggers=["validation layer", "guard clauses", "boolean API"], related=["1.1.8"])
T("1.1.7", concepts=["decomposition", "iterative improvement", "fixed points"],
    tasks=["Break numerical/iterative algorithms into guess, improve, good-enough?", "Implement Newton-style loops with explicit termination predicates"],
    triggers=["iterative solver", "retry loop", "convergence"], related=["1.2.1", "1.1.8"])
T("1.1.8", concepts=["black-box abstraction", "barrier between use and implementation", "indistinguishable implementations"],
    tasks=["Hide representation behind a small public API", "Swap implementations without changing clients", "Document only pre/post conditions at boundaries"],
    triggers=["interface design", "refactor internals", "module boundary"], invariants=["Clients depend on contract, not representation"],
    related=["2.1.2", "2.4"])
T("1.2", concepts=["process shapes", "resource use", "time vs space"],
    tasks=["Classify algorithms as iterative vs recursive before coding", "Estimate stack/heap from process shape not syntax"],
    triggers=["performance review", "recursion vs loop choice"], related=["1.2.1", "1.2.3"])
T("1.2.1", concepts=["linear recursion", "iteration", "tail position", "state variables"],
    tasks=["Rewrite accidental linear recursion into iteration when stack matters", "Use explicit state variables instead of implicit call-stack state"],
    triggers=["stack overflow risk", "hot loop", "state machine"], related=["5.4.2"])
T("1.2.2", concepts=["tree recursion", "divide-and-conquer", "redundant subproblems"],
    tasks=["Recognize overlapping subproblems in naive tree recursion", "Introduce memoization or dynamic programming tables"],
    triggers=["Fibonacci-style blow-up", "exponential recursion"], related=["1.2.3"])
T("1.2.3", concepts=["orders of growth", "asymptotic analysis", "theta notation"],
    tasks=["State Big-O/Theta expectations in specs before implementation", "Compare algorithm families by growth rate not constant factors alone"],
    triggers=["scalability", "algorithm choice", "SLA sizing"], related=["5.2.4"])
T("1.2.4", concepts=["fast exponentiation", "repeated squaring", "log-depth processes"],
    tasks=["Reduce repeated work in power/aggregate loops via divide-and-conquer", "Prefer log-depth processes over linear chains for large inputs"],
    triggers=["pow", "batch aggregation", "exponentiation"], related=["1.2.3"])
T("1.2.5", concepts=["GCD", "Euclidean algorithm", "invariants in loops"],
    tasks=["Use number-theoretic reductions to simplify scheduling/resource problems", "Prove loop invariants when correctness is non-obvious"],
    triggers=["scheduling", "ratio reduction", "loop proof"], related=["1.2.1"])
T("1.2.6", concepts=["probabilistic methods", "Fermat test", "randomized primality"],
    tasks=["Add randomized checks only with explicit error bounds documented", "Separate deterministic core from probabilistic wrapper"],
    triggers=["randomized test", "Monte Carlo check"], related=["1.1.8"])
T("1.3", concepts=["higher-order procedures", "functional abstraction", "strategy parameterization"],
    tasks=["Parameterize algorithms by behavior (callbacks/strategies) not by duplicated code", "Build map/filter/reduce-style interfaces over domain collections"],
    triggers=["DRY refactor", "strategy pattern", "higher-order API"], related=["1.3.1", "2.2.3"])
T("1.3.1", concepts=["procedures as arguments", "mapping", "filtering"],
    tasks=["Implement map/filter/fold once and reuse across domains", "Pass comparison or transformation hooks instead of copying loops"],
    triggers=["collection pipeline", "callback injection"], related=["2.2.3"])
T("1.3.2", concepts=["lambda", "anonymous procedures", "lexical scope in closures"],
    tasks=["Use small inline transformers at call sites when naming adds noise", "Capture lexical environment intentionally when returning functions"],
    triggers=["inline callback", "closure", "lambda"], related=["3.2.3"])
T("1.3.3", concepts=["general methods", "fixed-point", "Newton-Raphson template"],
    tasks=["Extract a solve(f, transform, close?) template for families of numeric problems", "Reuse improve/good-enough? structure across features"],
    triggers=["generic solver", "template method"], related=["1.1.7"])
T("1.3.4", concepts=["procedures as returned values", "closure", "function factories"],
    tasks=["Build factories that close over configuration (make-reporter, make-validator)", "Avoid leaking mutable env unless assignment is deliberate"],
    triggers=["factory", "currying", "partial application"], related=["3.1.1", "3.2.3"])

# --- Chapter 2 ---
T("2", concepts=["data abstraction", "representation independence", "closure property"],
    tasks=["Define ADTs before picking concrete structures", "Ensure combining operations return values of the same abstract type"],
    triggers=["new domain model", "ADT design"], related=["2.1", "2.2"])
T("2.1", concepts=["data abstraction", "constructors/selectors", "contracts"],
    tasks=["Specify constructor/selector contracts for a new type", "Keep users on abstract operations, not concrete fields"],
    triggers=["new type", "API for data"], related=["2.1.2"])
T("2.1.1", concepts=["rational numbers", "pairs", "layered implementation"],
    tasks=["Model composite values as pairs with operations closed over the type", "Implement one representation, expose only make-X and selectors"],
    triggers=["composite value type", "fractions", "pairs"], related=["2.1.2"])
T("2.1.2", concepts=["abstraction barriers", "levels of abstraction", "leaky interfaces"],
    tasks=["Draw barrier lines: which layer may call which selectors", "Prevent clients from reaching through to representation"],
    triggers=["layer violation", "encapsulation audit"], invariants=["No cross-layer poking at foreign representation"],
    related=["1.1.8", "2.4"])
T("2.1.3", concepts=["data as whatever satisfies contracts", "axiomatic definition", "multiple representations"],
    tasks=["Define data by laws (constructors/selectors equations) before storage layout", "Prove two implementations equivalent via contract laws"],
    triggers=["interface contract", "representation swap"], related=["2.4.1"])
T("2.1.4", concepts=["interval arithmetic", "error bounds", "uncertainty"],
    tasks=["Propagate min/max or error intervals through computations", "Document uncertainty on outputs when inputs are approximate"],
    triggers=["floating error", "tolerance bands", "intervals"], related=["2.1.3"])
T("2.2", concepts=["closure", "hierarchical data", "sequences"],
    tasks=["Choose list/tree APIs that close under map/filter", "Represent nested structures without special-case explosion"],
    triggers=["nested JSON", "trees", "sequences"], related=["2.2.1", "2.2.3"])
T("2.2.1", concepts=["cons/list structure", "sequence operations"],
    tasks=["Implement list ADT with car/cdr or head/tail equivalents", "Keep list algorithms structural, not index-hacky unless needed"],
    triggers=["linked list", "sequence ADT"], related=["3.3.1"])
T("2.2.2", concepts=["trees", "hierarchical structures", "structural recursion"],
    tasks=["Write tree traversals as structural recursion on type tags", "Model file systems, ASTs, org charts as hierarchical data"],
    triggers=["AST", "tree walk", "nested structure"], related=["2.3.4"])
T("2.2.3", concepts=["sequence as interface", "map/filter/accumulate", "pipeline style"],
    tasks=["Expose conventional sequence ops so clients stay at pipeline level", "Chain transformations without exposing intermediate representation"],
    triggers=["data pipeline", "ETL", "collection API"], related=["1.3.1", "3.5"])
T("2.2.4", concepts=["DSL for pictures", "combinators", "closure in graphics"],
    tasks=["Build small combinator DSLs (tiling, beside, rotate) for repetitive layout", "Keep domain language expressions composable"],
    triggers=["layout DSL", "combinator API", "picture language"], related=["2.2"])
T("2.3", concepts=["symbolic data", "quotation", "metalinguistic data"],
    tasks=["Represent formulas/rules as data for interpreters", "Separate code from quoted data explicitly"],
    triggers=["DSL", "rules engine", "symbolic expressions"], related=["2.3.1", "4.1.2"])
T("2.3.1", concepts=["quotation", "symbols", "self-describing data"],
    tasks=["Design AST nodes that can be inspected as data", "Avoid eval on user strings; treat quoted forms as data"],
    triggers=["AST literals", "quoted forms", "symbols"], related=["4.1.5"])
T("2.3.2", concepts=["symbolic differentiation", "recursive data dispatch", "tagged types"],
    tasks=["Implement recursive functions that dispatch on expression type tags", "Extend algebraic manipulators by case, not by string hacking"],
    triggers=["symbolic math", "CAS", "term rewriting"], related=["2.5.3"])
T("2.3.3", concepts=["set representations", "trade-offs in representations"],
    tasks=["Pick set representation (list/tree/btree) based on operation mix", "Benchmark operation profiles before committing"],
    triggers=["set API", "membership", "duplicate detection"], related=["2.4"])
T("2.3.4", concepts=["Huffman trees", "optimal codes", "greedy + tree structure"],
    tasks=["Build prefix codes from frequency data", "Use trees for weighted aggregation problems"],
    triggers=["compression", "priority merge", "coding tree"], related=["2.2.2"])
T("2.4", concepts=["multiple representations", "generic interfaces", "additivity"],
    tasks=["Support rectangular vs polar without case-splitting at every call site", "Route operations via generic dispatch table"],
    triggers=["multi-representation type", "plugin types"], related=["2.4.3", "2.5"])
T("2.4.1", concepts=["complex numbers", "coexistence of representations"],
    tasks=["Implement operations that work across representations via conversion or dispatch", "Keep conversion at barriers, not scattered"],
    triggers=["dual representation", "complex", "coordinate systems"], related=["2.4.2"])
T("2.4.2", concepts=["tagged data", "type tags", "discriminated unions"],
    tasks=["Attach explicit tags to values crossing generic boundaries", "Use tagged unions instead of boolean flags for variants"],
    triggers=["variant type", "tagged union", "discriminated union"], related=["2.4.3"])
T("2.4.3", concepts=["data-directed programming", "operation/type table", "open extension"],
    tasks=["Build op×type dispatch tables for extensible plugins", "Add new types/ops without editing central switch"],
    triggers=["plugin system", "dispatch table", "open types"], related=["2.5.1"])
T("2.5", concepts=["generic arithmetic", "coercion", "tower of types"],
    tasks=["Design numeric or unit systems with explicit coercion paths", "Document raising/lowering between type levels"],
    triggers=["units", "mixed numeric types", "coercion"], related=["2.5.2"])
T("2.5.1", concepts=["generic operations", "type tags", "default methods"],
    tasks=["Implement generic + with fallback and type-specific methods", "Centralize generic install/register API"],
    triggers=["generic function", "multimethod sketch"], related=["2.4.3"])
T("2.5.2", concepts=["cross-type operations", "coercion towers", "compatibility"],
    tasks=["Map legal operation/type pairs explicitly before runtime surprises", "Fail on unsupported mixes rather than silent cast"],
    triggers=["mixed types", "unit conversion", "coercion graph"], related=["2.5.1"])
T("2.5.3", concepts=["symbolic algebra", "rule application", "generic simplify"],
    tasks=["Apply rewrite rules until normal form on symbolic terms", "Keep algebra extensible via rule sets"],
    triggers=["simplify", "rewrite rules", "symbolic engine"], related=["2.3.2"])

# --- Chapter 3 ---
T("3", concepts=["state", "modularity", "objects", "assignment costs"],
    tasks=["Audit where mutation enters a design", "Prefer functional core before introducing local state", "Document identity vs value for mutable objects"],
    triggers=["stateful feature", "object model", "mutation audit"], related=["3.1", "3.2"])
T("3.1", concepts=["assignment", "local state", "set!", "object identity"],
    tasks=["Encapsulate mutation in constructors (make-account style)", "List every mutable location before adding features"],
    triggers=["mutable object", "setter", "account/session state"], related=["3.1.3"])
T("3.1.1", concepts=["local state variables", "message-passing objects", "encapsulated mutation"],
    tasks=["Expose state only via operations (deposit/withdraw), not raw fields", "Use factory functions that return operation bundles"],
    triggers=["OOP sketch", "account object", "encapsulated state"], related=["3.2.3"])
T("3.1.2", concepts=["benefits of assignment", "modeling reality", "time-varying quantities"],
    tasks=["Justify each mutable field against modeling requirement", "Use state when the world being modeled changes over time"],
    triggers=["session", "counter", "cache with semantics"], related=["3.1.1"])
T("3.1.3", concepts=["costs of assignment", "referential transparency loss", "aliasing", "identity"],
    tasks=["Trace bugs from shared mutable references and order dependence", "Avoid duplicate spawns/sessions by naming identity explicitly", "Prefer immutable values where substitution reasoning is needed"],
    triggers=["double playback", "stale reference", "aliasing bug", "race on mutable field"],
    invariants=["Document who may mutate each cell; no silent shared mutation"],
    related=["3.2.3", "3.4"])
T("3.2", concepts=["environment model", "frames", "closures"],
    tasks=["Draw environment diagrams for closures capturing mutable cells", "Predict variable binding from lexical scope + assignment"],
    triggers=["closure bug", "stale closure", "wrong captured variable"], related=["3.2.3"])
T("3.2.1", concepts=["evaluation rules with assignment", "sequencing"],
    tasks=["Specify evaluation order when assignments interleave with calls", "Make sequencing explicit where order matters"],
    triggers=["evaluation order", "statement sequence"], related=["4.1.1"])
T("3.2.2", concepts=["procedure application with environments", "parameter binding"],
    tasks=["Model parameter binding as fresh frame per call", "Avoid accidental shared bindings across invocations"],
    triggers=["parameter shadowing", "call frame"], related=["3.2.3"])
T("3.2.3", concepts=["frames as local state store", "closure captures frame"],
    tasks=["Map instance fields to environment frames mentally", "Fix bugs where two objects share a frame/binding accidentally"],
    triggers=["per-instance state", "closure over loop var", "shared binding bug"],
    related=["3.1.1", "3.1.3"])
T("3.2.4", concepts=["internal definitions", "sequential scan", "name hoisting issues"],
    tasks=["Order internal definitions so names exist before use", "Mirror let/const temporal dead zone discipline in other languages"],
    triggers=["internal def", "forward reference", "TDZ"], related=["4.1.6"])
T("3.3", concepts=["mutable data structures", "queues", "tables", "simulation"],
    tasks=["Implement mutable structures with explicit mutators and invariants", "Use queues for producer/consumer buffering with clear front/rear"],
    triggers=["queue", "mutable graph", "simulator"], related=["3.3.2"])
T("3.3.1", concepts=["mutable pairs", "list mutation", "sharing structure"],
    tasks=["Detect accidental list sharing via set-cdr!", "Document which list spines may be shared"],
    triggers=["in-place list edit", "shared tail", "mutation on list"], related=["3.1.3"])
T("3.3.2", concepts=["queues", "FIFO invariants", "mutable front/rear"],
    tasks=["Implement FIFO with O(1) enqueue/dequeue and explicit invariants", "Use queues for job buffers, audio chunks, event pipes"],
    triggers=["job queue", "buffer", "FIFO", "work backlog"], related=["3.3.1"])
T("3.3.3", concepts=["one-dimensional tables", "key lookup", "mutable association"],
    tasks=["Build key→value tables with get/put discipline", "Namespace table keys to avoid collisions"],
    triggers=["lookup table", "registry", "association list"], related=["2.4.3"])
T("3.3.4", concepts=["digital simulation", "wires", "agenda", "propagate signals"],
    tasks=["Model event-driven systems with signal propagation and gates", "Schedule actions on simulated time/agenda"],
    triggers=["simulation", "circuit", "event propagation"], related=["3.3.5"])
T("3.3.5", concepts=["constraint propagation", "nondirectional dependencies", "multi-way relations"],
    tasks=["Express relations where no variable is privileged as input", "Propagate constraints until network settles"],
    triggers=["spreadsheet-like", "constraints", "reactive sync"], related=["3.3.4"])
T("3.4", concepts=["concurrency", "nondeterministic interleaving", "synchronization"],
    tasks=["Identify races from interleaved operations on shared state", "Serialize access or use transactional boundaries"],
    triggers=["async", "threads", "parallel", "race"], related=["3.4.2", "3.1.3"])
T("3.4.1", concepts=["parallelism vs concurrency", "time ordering", "interleaving"],
    tasks=["Assume arbitrary interleaving when reasoning about correctness", "Reproduce Heisenbug scenarios with deliberate yield points"],
    triggers=["flaky test", "intermittent bug", "async ordering"], related=["3.4.2"])
T("3.4.2", concepts=["mutex", "serialization", "compare-and-set patterns"],
    tasks=["Guard shared mutable resources with explicit serializers", "Minimize critical sections; document lock order"],
    triggers=["lock", "mutex", "semaphore", "atomic"], related=["3.1.3"])
T("3.5", concepts=["streams", "delayed evaluation", "functional modularity vs objects"],
    tasks=["Represent infinite or lazy sequences without forcing full materialization", "Choose stream style vs object style for modularity"],
    triggers=["lazy list", "infinite sequence", "streaming"], related=["4.2", "3.5.5"])
T("3.5.1", concepts=["delayed cons", "memoized promises"],
    tasks=["Implement lazy tails with force/memoize once semantics", "Avoid re-computation on repeated stream access"],
    triggers=["lazy tail", "promise", "memoized delay"], related=["4.2.2"])
T("3.5.2", concepts=["infinite streams", "integers-from", "lazy map/filter"],
    tasks=["Generate unbounded streams with take/drop client control", "Never evaluate entire infinite stream in consumer"],
    triggers=["infinite iterator", "lazy range", "stream take"], related=["3.5.1"])
T("3.5.3", concepts=["stream paradigm", "signal processing style"],
    tasks=["Wire stream operators (map/filter/accumulate) for audio/event pipelines", "Keep stream processing stateless between stages where possible"],
    triggers=["stream pipeline", "signal chain", "TTS chunk stream"], related=["2.2.3"])
T("3.5.4", concepts=["delay vs lazy evaluation pitfalls", "strictness points"],
    tasks=["Mark strictness boundaries where delay must be forced", "Prevent holding references that pin huge thunks"],
    triggers=["memory leak thunk", "accidental strict eval"], related=["4.2.1"])
T("3.5.5", concepts=["functional modularity vs object modularity", "time and state in objects"],
    tasks=["Choose object model when time-sequenced state is essential", "Choose functional streams when transformation pipeline dominates"],
    triggers=["architecture choice", "state vs pipeline"], related=["3.1", "3.5"])

# --- Chapter 4 ---
T("4", concepts=["metalinguistic abstraction", "interpreters", "embedded languages"],
    tasks=["Build eval/apply loop before features", "Treat programs as data when building tools", "Separate syntax analysis from execution"],
    triggers=["interpreter", "DSL", "eval", "meta-circular"], related=["4.1"])
T("4.1", concepts=["metacircular evaluator", "eval/apply", "special forms", "environments"],
    tasks=["Implement eval/apply mutual recursion for a host or embedded language", "Represent environments as frame chains"],
    triggers=["MCE", "eval apply", "interpreter core"], related=["4.1.1", "5.4"])
T("4.1.1", concepts=["eval/apply core", "clauses for each syntactic form"],
    tasks=["Write one eval case per syntactic form, one apply case per call type", "Keep eval/apply the only mutual recursion hub"],
    triggers=["interpreter skeleton", "eval dispatch"], related=["5.4.1"])
T("4.1.2", concepts=["expression AST", "quotation", "list structure as programs"],
    tasks=["Define AST constructors/predicates for all surface forms", "Serialize/deserialize programs as s-expressions or JSON isomorphs"],
    triggers=["AST", "parse tree", "quoted program"], related=["2.3.1"])
T("4.1.3", concepts=["environment frames", "lookup/set!", "procedure objects"],
    tasks=["Implement frame chains with define/lookup/set", "Represent procedures as env+params+body triples"],
    triggers=["runtime env", "closure representation"], related=["3.2.3"])
T("4.1.4", concepts=["REPL driver", "read-eval-print loop"],
    tasks=["Wrap evaluator in driver loop for interactive tooling", "Log each read/eval/print cycle for agent REPLs"],
    triggers=["REPL", "interactive tool", "agent loop"], related=["1.1.3"])
T("4.1.5", concepts=["programs as data", "homogeneous lists", "code generation"],
    tasks=["Generate code from templates stored as data", "Use quasiquote-style builders for macros/codegen"],
    triggers=["codegen", "macro", "programs as data"], related=["2.3.1"])
T("4.1.6", concepts=["internal definitions", "scan-out definitions", "simultaneous binding"],
    tasks=["Transform internal defs so names are bound before body execution", "Fix letrec/TDZ analogs in hand-rolled interpreters"],
    triggers=["letrec", "forward def", "internal define"], related=["3.2.4"])
T("4.1.7", concepts=["syntax analysis separate from execution", "compiler front-end"],
    tasks=["Split parse → AST → eval phases in tools", "Cache analyzed AST instead of re-parsing"],
    triggers=["parser pipeline", "compile phase"], related=["5.5.1"])
T("4.2", concepts=["lazy evaluation", "normal vs applicative order", "thunks"],
    tasks=["Choose lazy vs strict evaluation policy per binding form", "Implement delayed arguments with thunk + force"],
    triggers=["lazy eval", "thunk", "call-by-need"], related=["3.5", "4.2.1"])
T("4.2.1", concepts=["normal order", "applicative order", "strictness"],
    tasks=["Document whether arguments evaluate before call", "Detect non-termination from unnecessary strictness"],
    triggers=["evaluation strategy", "strictness analysis"], related=["1.1.5"])
T("4.2.2", concepts=["lazy interpreter", "delayed arguments", "memoized thunks"],
    tasks=["Extend evaluator with delay/force primitives", "Memoize forced thunks for call-by-need"],
    triggers=["lazy interpreter", "promise in eval"], related=["3.5.1"])
T("4.2.3", concepts=["streams from lazy lists", "delay/stream ADT"],
    tasks=["Implement stream ADT atop lazy list machinery", "Share stream utilities between Ch3 and Ch4 evaluators"],
    triggers=["stream ADT in interpreter"], related=["3.5.1"])
T("4.3", concepts=["nondeterministic computing", "amb", "search", "backtracking"],
    tasks=["Model search problems with try/fail/backtrack", "Separate nondeterministic search from deterministic validation"],
    triggers=["search", "backtrack", "SAT sketch", "puzzle solver"], related=["4.3.1"])
T("4.3.1", concepts=["amb", "failure continuation", "depth-first search"],
    tasks=["Implement amb/fail with continuation stack", "Prune search branches early with constraints"],
    triggers=["backtracking", "amb", "DFS search"], related=["4.3.3"])
T("4.3.2", concepts=["nondeterministic examples", "generate and test"],
    tasks=["Structure solvers as generate candidates + test constraints", "Keep generators pure where possible"],
    triggers=["generate and test", "puzzle", "scheduling search"], related=["4.3.1"])
T("4.3.3", concepts=["amb evaluator implementation", "driver with retry"],
    tasks=["Build evaluator driver that retries on failure", "Surface all solutions vs first solution as policy"],
    triggers=["all-solutions", "retry loop in interpreter"], related=["4.3.1"])
T("4.4", concepts=["logic programming", "facts/rules", "queries", "unification"],
    tasks=["Represent knowledge as facts + inference rules", "Answer queries via unification and backtracking"],
    triggers=["rules engine", "prolog-like", "logic queries"], related=["4.4.4"])
T("4.4.1", concepts=["deductive retrieval", "pattern-directed inference"],
    tasks=["Index facts for pattern lookup", "Treat queries as goals to prove"],
    triggers=["knowledge base", "query API"], related=["4.4.4.3"])
T("4.4.2", concepts=["query system architecture", "unify/backtrack overview"],
    tasks=["Sketch query processor: parse → unify → extend frame → backtrack", "Document query language semantics before coding"],
    triggers=["query planner", "logic layer design"], related=["4.4.4"])
T("4.4.3", concepts=["logic vs mathematical logic", "limitations", "not general theorem proving"],
    tasks=["Set expectations: Horn clauses, not arbitrary first-order proofs", "Avoid promising completeness where system is restricted"],
    triggers=["logic programming scope", "capability doc"], related=["4.4.4"])
T("4.4.4", concepts=["query system implementation", "frames", "streams of results"],
    tasks=["Orchestrate driver + evaluator + DB + unifier modules", "Stream solutions instead of materializing all answers"],
    triggers=["implement query engine"], related=["4.4.4.1"])
T("4.4.4.1", concepts=["driver loop", "instantiation", "query/process"],
    tasks=["Implement read-query/print-answer driver with backtracking retry", "Instantiate query variables in answer display"],
    triggers=["query REPL", "solution printer"], related=["4.1.4"])
T("4.4.4.2", concepts=["query evaluator", "and/or/not", "laziness in conjunction"],
    tasks=["Evaluate and/or/not with stream-producing conjunctions", "Short-circuit using stream emptiness"],
    triggers=["query eval", "conj/disj"], related=["4.4.4.6"])
T("4.4.4.3", concepts=["pattern matching assertions", "unify on database lookup"],
    tasks=["Match query patterns against stored assertions", "Return frames extending bindings"],
    triggers=["pattern match DB", "fact lookup"], related=["4.4.4.4"])
T("4.4.4.4", concepts=["rules", "unification", "apply bindings"],
    tasks=["Implement unify for variables, pairs, constants", "Apply rules by unifying conclusion with goal"],
    triggers=["unifier", "rule engine"], related=["2.4.3"])
T("4.4.4.5", concepts=["assertion database", "assert!/query"],
    tasks=["Maintain fact store with indexing by predicate", "Separate extension (assert) from query path"],
    triggers=["fact store", "KB insert"], related=["4.4.4.3"])
T("4.4.4.6", concepts=["stream operations in query engine", "delayed disjunction"],
    tasks=["Use stream-of-frames to represent partial solutions", "Interleave stream branches for fair search where needed"],
    triggers=["lazy OR", "frame stream"], related=["3.5"])
T("4.4.4.7", concepts=["query syntax procedures", "parse query micro-language"],
    tasks=["Parse query DSL into internal form before eval", "Keep syntax procedures separate from semantics"],
    triggers=["query parser", "DSL parse"], related=["4.1.7"])
T("4.4.4.8", concepts=["frames", "bindings", "variable association lists"],
    tasks=["Represent frames as alists of var→value with lexical chaining", "Copy/extend frames on new bindings"],
    triggers=["binding frame", "environment in logic engine"], related=["3.2.3", "4.1.3"])

# --- Chapter 5 ---
T("5", concepts=["register machines", "low-level control", "compilation", "GC"],
    tasks=["Express critical control paths as explicit state machines", "Relate high-level constructs to register/stack implementations", "Plan memory lifecycle for long-running processes"],
    triggers=["performance critical path", "runtime design", "VM sketch"], related=["5.4", "5.5"])
T("5.1", concepts=["register machine language", "controller/data paths"],
    tasks=["Describe algorithms as labeled instruction sequences", "Factor controller from data paths mentally"],
    triggers=["state machine codegen", "microcode"], related=["5.4"])
T("5.1.1", concepts=["register machine syntax", "assign/test/goto"],
    tasks=["Write pseudo-assembly for hot paths before optimizing code", "Use assign/test/goto discipline in docs for tricky control"],
    triggers=["pseudo-asm", "control flow doc"], related=["5.1.5"])
T("5.1.2", concepts=["abstraction in machine design", "subroutines at machine level"],
    tasks=["Name machine subroutines for reusable control patterns", "Hide data-path details behind controller calls"],
    triggers=["microcode subroutine", "control abstraction"], related=["5.1.3"])
T("5.1.3", concepts=["subroutines", "return addresses", "link registers"],
    tasks=["Model call/return with explicit save-restore of continue registers", "Mirror this when implementing trampolines"],
    triggers=["trampoline", "callback return", "subroutine"], related=["5.1.4"])
T("5.1.4", concepts=["stack for recursion", "save restore registers"],
    tasks=["Implement recursive procedures with explicit stack frames", "Map language call stack to save/restore pattern"],
    triggers=["explicit stack", "recursive VM"], related=["5.4.2"])
T("5.1.5", concepts=["instruction set summary", "machine primitives"],
    tasks=["Keep machine primitive set minimal and orthogonal", "Document instruction semantics table for simulator"],
    triggers=["ISA summary", "opcode table"], related=["5.2"])
T("5.2", concepts=["simulator", "assembler", "instrumentation"],
    tasks=["Simulate register machine before hardware/emulator commit", "Measure steps via simulator counters"],
    triggers=["simulator", "step count", "machine test"], related=["5.2.4"])
T("5.2.1", concepts=["machine model", "registers stacks", "PC"],
    tasks=["Implement register file + PC + flag state for tooling", "Single-step execution API for debugging"],
    triggers=["VM state", "step debugger"], related=["5.4"])
T("5.2.2", concepts=["assembler", "labels", "instruction expansion"],
    tasks=["Two-pass assemble: collect labels then emit code", "Support symbolic labels in hand-written machine code"],
    triggers=["assembler", "label resolution"], related=["5.5.1"])
T("5.2.3", concepts=["execute instruction templates", "dispatch on opcode"],
    tasks=["Generate execute procedures per opcode from declarative spec", "Table-driven instruction implementation"],
    triggers=["opcode dispatch", "interpreter table"], related=["4.1.1"])
T("5.2.4", concepts=["performance monitoring", "instruction counting"],
    tasks=["Instrument hot loops with instruction/step counters", "Compare algorithms by simulated cost before profiling prod"],
    triggers=["benchmark harness", "instruction count"], related=["1.2.3"])
T("5.3", concepts=["memory allocation", "garbage collection", "heap"],
    tasks=["Plan object lifetime and collection strategy for long-running agents", "Use vector-like memory model for uniform pointers"],
    triggers=["memory leak", "GC", "heap design"], related=["5.3.2"])
T("5.3.1", concepts=["memory as vectors", "typed pointers", "index addressing"],
    tasks=["Represent heap as integer-indexed vector with tag bits", "Centralize pointer arithmetic in one module"],
    triggers=["arena", "blob heap", "pointer index"], related=["5.3.2"])
T("5.3.2", concepts=["stop-and-copy GC", "infinite memory illusion", "root tracing"],
    tasks=["Identify GC roots (stacks, globals, registers)", "Implement copy GC or reference counting policy explicitly"],
    triggers=["GC design", "memory pressure", "root set"], related=["3.3.1"])
T("5.4", concepts=["explicit-control evaluator", "register machine eval"],
    tasks=["Translate eval/apply into register machine with explicit continuations", "Preserve tail-call behavior in low-level design"],
    triggers=["compile eval", "explicit eval VM"], related=["4.1", "5.5"])
T("5.4.1", concepts=["explicit eval/apply loops", "continuations as registers"],
    tasks=["Name continue registers for each eval/apply return point", "Document continuation-passing structure in eval"],
    triggers=["CPS", "continue register", "low-level eval"], related=["4.1.1"])
T("5.4.2", concepts=["tail recursion", "tail calls without stack growth"],
    tasks=["Implement tail-call optimization in interpreters and VMs", "Rewrite mutual recursion to tail form when stack bounded"],
    triggers=["TCO", "stack overflow recursion", "tail call"], related=["1.2.1"])
T("5.4.3", concepts=["assignments definitions in explicit evaluator", "set! paths"],
    tasks=["Wire assignment/definition to environment mutation in VM", "Keep assign path separate from apply path"],
    triggers=["VM assignment", "store opcode"], related=["3.1"])
T("5.4.4", concepts=["running explicit evaluator", "global machine"],
    tasks=["Bootstrap machine with install primitives + top-level driver", "Integration test full programs on register simulator"],
    triggers=["run VM", "integration eval"], related=["4.1.4"])
T("5.5", concepts=["compilation", "linking", "lexical addresses"],
    tasks=["Compile hot paths instead of interpreting when cost matters", "Preserve semantics across compile/link stages"],
    triggers=["compiler", "bytecode", "AOT"], related=["4.1.7"])
T("5.5.1", concepts=["compiler structure", "front/middle/back", "instruction sequences"],
    tasks=["Split compile into translate → link → install phases", "Represent output as composable instruction sequences"],
    triggers=["compiler pipeline", "codegen phases"], related=["4.1.7"])
T("5.5.2", concepts=["compiling expressions", "target registers", "tail-preserving compile"],
    tasks=["Compile each expr form to register-targeting code", "Preserve tail position when compiling calls"],
    triggers=["expr codegen", "register target"], related=["5.5.3"])
T("5.5.3", concepts=["compiling combinations", "argument evaluation order", "apply linkage"],
    tasks=["Compile call sequences with explicit eval-args + apply glue", "Document evaluation order in compiled code"],
    triggers=["call codegen", "apply linkage"], related=["5.5.2"])
T("5.5.4", concepts=["linking instruction sequences", "append/merge seq"],
    tasks=["Provide append-seq that preserves labels and linkage", "Compose compiler outputs without manual patch"],
    triggers=["linker", "seq append", "label fixup"], related=["5.2.2"])
T("5.5.5", concepts=["compiled code example", "walkthrough"],
    tasks=["Maintain one annotated compile example in docs for onboarding", "Diff compiled output when codegen changes"],
    triggers=["compiler regression", "example trace"], related=["5.5.2"])
T("5.5.6", concepts=["lexical addressing", "frame pointers", "static distances"],
    tasks=["Resolve variables to frame index + displacement in compiler", "Eliminate runtime name lookup in compiled code"],
    triggers=["lexical address", "closure compile", "static upvalue"], related=["3.2.3"])
T("5.5.7", concepts=["compiled + interpreted interop", "apply compiled procedure"],
    tasks=["Define calling convention between compiled and interpreted code", "Install compiled procedures into same environment model"],
    triggers=["FFI to VM", "mixed mode", "compiled primitive install"], related=["5.4.4"])


def fetch_index() -> str:
    req = urllib.request.Request(INDEX_URL, headers={"User-Agent": "mbe-sicp-generator/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def parse_entries(html: str) -> list[dict]:
    entries = []
    for m in re.finditer(r'href="([^"]+\.xhtml)(#[^"]+)?">([^<]+)', html):
        file, anchor, title = m.group(1), (m.group(2) or "").lstrip("#"), unescape(m.group(3).strip())
        if file in SKIP_FILES:
            continue
        url = BASE + file + (f"#{anchor}" if anchor else "")
        entries.append({"file": file, "anchor": anchor, "title": title, "url": url})

    seen: set[str] = set()
    unique: list[dict] = []
    for e in entries:
        if e["url"] not in seen:
            seen.add(e["url"])
            unique.append(e)

    for e in unique:
        m = re.match(r"^(\d+(?:\.\d+)*)\s+(.+)$", e["title"])
        if m:
            sid, name = m.group(1), m.group(2)
        else:
            sid, name = None, e["title"]
        if sid and sid in TITLE_FIXES:
            name = TITLE_FIXES[sid]
        e["id"] = sid
        e["name"] = name
        if sid:
            parts = sid.split(".")
            e["depth"] = len(parts)
            e["chapter"] = int(parts[0])
            e["parent"] = ".".join(parts[:-1]) if len(parts) > 1 else None
            e["kind"] = ["chapter", "section", "subsection", "subsubsection"][min(len(parts) - 1, 3)]
        else:
            e["depth"] = 0
            e["chapter"] = None
            e["parent"] = None
            e["kind"] = "meta"
    return unique


def inherit_tasks(sid: str | None) -> dict:
    if not sid:
        return {
            "concepts": ["meta"],
            "tasks": ["Orientation only; prefer numbered sections for engineering work"],
            "triggers": [],
            "invariants": [],
            "related": [],
        }
    if sid in TASKS:
        return TASKS[sid]
    # Walk up parent chain
    parts = sid.split(".")
    while len(parts) > 1:
        parts = parts[:-1]
        parent = ".".join(parts)
        if parent in TASKS:
            base = TASKS[parent]
            return {
                "concepts": base["concepts"] + [f"(inherits themes from §{parent})"],
                "tasks": [f"Decompose using guidance from parent §{parent}"] + base["tasks"][:2],
                "triggers": base["triggers"],
                "invariants": base["invariants"],
                "related": [parent] + base["related"][:3],
            }
    return {
        "concepts": ["see chapter overview"],
        "tasks": ["Consult chapter-level entry for thematic tasks"],
        "triggers": [f"chapter {sid} work"],
        "invariants": [],
        "related": [sid],
    }


def build_toc(entries: list[dict]) -> dict:
    return {
        "title": "Structure and Interpretation of Computer Programs (2e)",
        "source": "Unofficial Texinfo HTML (sarabander)",
        "license": "CC BY-SA 4.0",
        "base_url": BASE,
        "index_url": INDEX_URL,
        "generated_by": "generate-references.py",
        "section_count": len(entries),
        "sections": entries,
    }


def render_task_index(entries: list[dict]) -> str:
    lines = [
        "# SICP Task Index (anchor-first)",
        "",
        "Every section in the sarabander HTML SICP edition appears below. "
        "**Engineering tasks** are derived from each anchor—not the other way around. "
        "When coding, select 1–3 relevant anchors, fetch live text via the `sicp` skill, "
        "then apply the invariants.",
        "",
        f"- **Index:** [{INDEX_URL}]({INDEX_URL})",
        f"- **Sections indexed:** {len(entries)}",
        "- **Companion:** `toc.json` (machine-readable)",
        "",
        "---",
        "",
    ]

    current_chapter = None
    for e in entries:
        sid = e["id"]
        if not sid:
            continue
        ch = e["chapter"]
        if ch != current_chapter:
            current_chapter = ch
            lines.append(f"## Chapter {ch}")
            lines.append("")

        heading = f"### §{sid} — {e['name']}"
        lines.append(heading)
        lines.append("")
        lines.append(f"- **URL:** {e['url']}")
        lines.append(f"- **Kind:** {e['kind']}")
        if e.get("parent"):
            lines.append(f"- **Parent:** §{e['parent']}")
        lines.append("")

        t = inherit_tasks(sid)
        lines.append("**Computational concepts:**")
        for c in t["concepts"]:
            lines.append(f"- {c}")
        lines.append("")
        lines.append("**Engineering tasks this anchor informs:**")
        for task in t["tasks"]:
            lines.append(f"- {task}")
        lines.append("")
        if t["triggers"]:
            lines.append("**Consult when (triggers):**")
            for tr in t["triggers"]:
                lines.append(f"- {tr}")
            lines.append("")
        if t["invariants"]:
            lines.append("**Design invariants:**")
            for inv in t["invariants"]:
                lines.append(f"- {inv}")
            lines.append("")
        if t["related"]:
            lines.append("**Related anchors:** " + ", ".join(f"§{r}" for r in t["related"]))
            lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines) + "\n"


def main():
    root = Path(__file__).resolve().parents[1]
    refs = root / "references"
    mbe = Path.home() / "mbe" / "sicp"
    refs.mkdir(parents=True, exist_ok=True)
    mbe.mkdir(parents=True, exist_ok=True)

    html = fetch_index()
    entries = parse_entries(html)

    missing = [e["id"] for e in entries if e["id"] and e["id"] not in TASKS]
    # Sections without explicit TASKS use inherit_tasks; report explicit coverage
    explicit = [e["id"] for e in entries if e["id"] and e["id"] in TASKS]
    print(f"sections: {len(entries)}, explicit TASKS: {len(explicit)}, missing explicit: {len(missing)}")

    toc = build_toc(entries)
    toc_path = refs / "toc.json"
    toc_path.write_text(json.dumps(toc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    index_md = render_task_index(entries)
    index_path = refs / "task-index.md"
    index_path.write_text(index_md, encoding="utf-8")

    # Mirror to ~/mbe curriculum (human-readable corpus)
    (mbe / "toc.json").write_text(toc_path.read_text(encoding="utf-8"), encoding="utf-8")
    (mbe / "task-index.md").write_text(index_md, encoding="utf-8")

    print(f"wrote {toc_path}")
    print(f"wrote {index_path}")
    print(f"mirrored to {mbe}")


if __name__ == "__main__":
    main()