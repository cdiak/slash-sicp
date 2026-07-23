# SICP Task Index (anchor-first)

Every section in the sarabander HTML SICP edition appears below. **Engineering tasks** are derived from each anchor—not the other way around. When coding, select 1–3 relevant anchors, fetch live text via the `sicp` skill, then apply the invariants.

- **Index:** [https://sarabander.github.io/sicp/html/index.xhtml](https://sarabander.github.io/sicp/html/index.xhtml)
- **Sections indexed:** 129
- **Companion:** `toc.json` (machine-readable)

---

## Chapter 1

### §1 — Building Abstractions with Procedures

- **URL:** https://sarabander.github.io/sicp/html/Chapter-1.xhtml#Chapter-1
- **Kind:** chapter

**Computational concepts:**
- procedural abstraction
- means of combination
- means of abstraction

**Engineering tasks this anchor informs:**
- Scaffold a new module API around small named procedures before growing implementations
- Choose decomposition strategy so each procedure has one identifiable job
- Prefer building complexity via composition rather than monolithic routines

**Consult when (triggers):**
- greenfield module
- API design
- first decomposition pass

**Design invariants:**
- Every exported unit should be composable with others via clear inputs/outputs

**Related anchors:** §1.1.8, §1.3

---

### §1.1 — The Elements of Programming

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1
- **Kind:** section
- **Parent:** §1

**Computational concepts:**
- primitive expressions
- combinations
- naming
- environment
- substitution model

**Engineering tasks this anchor informs:**
- Define the minimal vocabulary (primitives + combinators) for a new DSL or config language
- Document evaluation order before implementing an interpreter or pipeline
- Introduce names only after a compound expression is understood

**Consult when (triggers):**
- language design
- interpreter sketch
- pipeline semantics

**Related anchors:** §1.1.3, §1.1.5

---

### §1.1.1 — Expressions

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e1
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- prefix notation
- combinations
- operator/operand roles

**Engineering tasks this anchor informs:**
- Model function application syntax for an internal AST or CLI
- Keep evaluation rules uniform for n-ary operations

**Consult when (triggers):**
- AST design
- uniform call syntax

**Related anchors:** §1.1.3

---

### §1.1.2 — Naming and the Environment

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e2
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- environment
- name binding
- incremental definition

**Engineering tasks this anchor informs:**
- Design configuration/state registries with explicit name→value maps
- Support REPL-style incremental development in tools

**Consult when (triggers):**
- config registry
- symbol tables
- binding environments

**Related anchors:** §3.2.3

---

### §1.1.3 — Evaluating Combinations

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e3
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- recursive evaluation
- applicative order
- subexpression evaluation

**Engineering tasks this anchor informs:**
- Specify evaluation order for nested DSL forms
- Implement eval by structurally recursing on subexpressions first

**Consult when (triggers):**
- eval loop
- nested config
- recursive descent

**Related anchors:** §4.1.1

---

### §1.1.4 — Compound Procedures

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e4
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- compound procedures
- formal parameters
- body

**Engineering tasks this anchor informs:**
- Define procedure boundaries with explicit parameter contracts
- Separate operator definition from use sites

**Consult when (triggers):**
- function API
- procedure template

**Related anchors:** §1.1.8

---

### §1.1.5 — The Substitution Model for Procedure Application

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e5
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- substitution model
- applicative-order evaluation
- process vs procedure

**Engineering tasks this anchor informs:**
- Reason about local variable renaming when inlining or macro-expanding
- Predict stack depth from nested calls before optimizing

**Consult when (triggers):**
- inlining
- macro expansion
- mental execution trace

**Related anchors:** §3.2, §5.4.2

---

### §1.1.6 — Conditional Expressions and Predicates

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e6
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- predicates
- conditionals
- truth values

**Engineering tasks this anchor informs:**
- Design guard clauses that fail fast on invalid inputs
- Keep predicate names mirror domain questions

**Consult when (triggers):**
- validation layer
- guard clauses
- boolean API

**Related anchors:** §1.1.8

---

### §1.1.7 — Example: Square Roots by Newton’s Method

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e7
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- decomposition
- iterative improvement
- fixed points

**Engineering tasks this anchor informs:**
- Break numerical/iterative algorithms into guess, improve, good-enough?
- Implement Newton-style loops with explicit termination predicates

**Consult when (triggers):**
- iterative solver
- retry loop
- convergence

**Related anchors:** §1.2.1, §1.1.8

---

### §1.1.8 — Procedures as Black-Box Abstractions

- **URL:** https://sarabander.github.io/sicp/html/1_002e1.xhtml#g_t1_002e1_002e8
- **Kind:** subsection
- **Parent:** §1.1

**Computational concepts:**
- black-box abstraction
- barrier between use and implementation
- indistinguishable implementations

**Engineering tasks this anchor informs:**
- Hide representation behind a small public API
- Swap implementations without changing clients
- Document only pre/post conditions at boundaries

**Consult when (triggers):**
- interface design
- refactor internals
- module boundary

**Design invariants:**
- Clients depend on contract, not representation

**Related anchors:** §2.1.2, §2.4

---

### §1.2 — Procedures and the Processes They Generate

- **URL:** https://sarabander.github.io/sicp/html/1_002e2.xhtml#g_t1_002e2
- **Kind:** section
- **Parent:** §1

**Computational concepts:**
- process shapes
- resource use
- time vs space

**Engineering tasks this anchor informs:**
- Classify algorithms as iterative vs recursive before coding
- Estimate stack/heap from process shape not syntax

**Consult when (triggers):**
- performance review
- recursion vs loop choice

**Related anchors:** §1.2.1, §1.2.3

---

### §1.2.1 — Linear Recursion and Iteration

- **URL:** https://sarabander.github.io/sicp/html/1_002e2.xhtml#g_t1_002e2_002e1
- **Kind:** subsection
- **Parent:** §1.2

**Computational concepts:**
- linear recursion
- iteration
- tail position
- state variables

**Engineering tasks this anchor informs:**
- Rewrite accidental linear recursion into iteration when stack matters
- Use explicit state variables instead of implicit call-stack state

**Consult when (triggers):**
- stack overflow risk
- hot loop
- state machine

**Related anchors:** §5.4.2

---

### §1.2.2 — Tree Recursion

- **URL:** https://sarabander.github.io/sicp/html/1_002e2.xhtml#g_t1_002e2_002e2
- **Kind:** subsection
- **Parent:** §1.2

**Computational concepts:**
- tree recursion
- divide-and-conquer
- redundant subproblems

**Engineering tasks this anchor informs:**
- Recognize overlapping subproblems in naive tree recursion
- Introduce memoization or dynamic programming tables

**Consult when (triggers):**
- Fibonacci-style blow-up
- exponential recursion

**Related anchors:** §1.2.3

---

### §1.2.3 — Orders of Growth

- **URL:** https://sarabander.github.io/sicp/html/1_002e2.xhtml#g_t1_002e2_002e3
- **Kind:** subsection
- **Parent:** §1.2

**Computational concepts:**
- orders of growth
- asymptotic analysis
- theta notation

**Engineering tasks this anchor informs:**
- State Big-O/Theta expectations in specs before implementation
- Compare algorithm families by growth rate not constant factors alone

**Consult when (triggers):**
- scalability
- algorithm choice
- SLA sizing

**Related anchors:** §5.2.4

---

### §1.2.4 — Exponentiation

- **URL:** https://sarabander.github.io/sicp/html/1_002e2.xhtml#g_t1_002e2_002e4
- **Kind:** subsection
- **Parent:** §1.2

**Computational concepts:**
- fast exponentiation
- repeated squaring
- log-depth processes

**Engineering tasks this anchor informs:**
- Reduce repeated work in power/aggregate loops via divide-and-conquer
- Prefer log-depth processes over linear chains for large inputs

**Consult when (triggers):**
- pow
- batch aggregation
- exponentiation

**Related anchors:** §1.2.3

---

### §1.2.5 — Greatest Common Divisors

- **URL:** https://sarabander.github.io/sicp/html/1_002e2.xhtml#g_t1_002e2_002e5
- **Kind:** subsection
- **Parent:** §1.2

**Computational concepts:**
- GCD
- Euclidean algorithm
- invariants in loops

**Engineering tasks this anchor informs:**
- Use number-theoretic reductions to simplify scheduling/resource problems
- Prove loop invariants when correctness is non-obvious

**Consult when (triggers):**
- scheduling
- ratio reduction
- loop proof

**Related anchors:** §1.2.1

---

### §1.2.6 — Example: Testing for Primality

- **URL:** https://sarabander.github.io/sicp/html/1_002e2.xhtml#g_t1_002e2_002e6
- **Kind:** subsection
- **Parent:** §1.2

**Computational concepts:**
- probabilistic methods
- Fermat test
- randomized primality

**Engineering tasks this anchor informs:**
- Add randomized checks only with explicit error bounds documented
- Separate deterministic core from probabilistic wrapper

**Consult when (triggers):**
- randomized test
- Monte Carlo check

**Related anchors:** §1.1.8

---

### §1.3 — Formulating Abstractions with Higher-Order Procedures

- **URL:** https://sarabander.github.io/sicp/html/1_002e3.xhtml#g_t1_002e3
- **Kind:** section
- **Parent:** §1

**Computational concepts:**
- higher-order procedures
- functional abstraction
- strategy parameterization

**Engineering tasks this anchor informs:**
- Parameterize algorithms by behavior (callbacks/strategies) not by duplicated code
- Build map/filter/reduce-style interfaces over domain collections

**Consult when (triggers):**
- DRY refactor
- strategy pattern
- higher-order API

**Related anchors:** §1.3.1, §2.2.3

---

### §1.3.1 — Procedures as Arguments

- **URL:** https://sarabander.github.io/sicp/html/1_002e3.xhtml#g_t1_002e3_002e1
- **Kind:** subsection
- **Parent:** §1.3

**Computational concepts:**
- procedures as arguments
- mapping
- filtering

**Engineering tasks this anchor informs:**
- Implement map/filter/fold once and reuse across domains
- Pass comparison or transformation hooks instead of copying loops

**Consult when (triggers):**
- collection pipeline
- callback injection

**Related anchors:** §2.2.3

---

### §1.3.2 — Constructing Procedures Using Lambda

- **URL:** https://sarabander.github.io/sicp/html/1_002e3.xhtml#g_t1_002e3_002e2
- **Kind:** subsection
- **Parent:** §1.3

**Computational concepts:**
- lambda
- anonymous procedures
- lexical scope in closures

**Engineering tasks this anchor informs:**
- Use small inline transformers at call sites when naming adds noise
- Capture lexical environment intentionally when returning functions

**Consult when (triggers):**
- inline callback
- closure
- lambda

**Related anchors:** §3.2.3

---

### §1.3.3 — Procedures as General Methods

- **URL:** https://sarabander.github.io/sicp/html/1_002e3.xhtml#g_t1_002e3_002e3
- **Kind:** subsection
- **Parent:** §1.3

**Computational concepts:**
- general methods
- fixed-point
- Newton-Raphson template

**Engineering tasks this anchor informs:**
- Extract a solve(f, transform, close?) template for families of numeric problems
- Reuse improve/good-enough? structure across features

**Consult when (triggers):**
- generic solver
- template method

**Related anchors:** §1.1.7

---

### §1.3.4 — Procedures as Returned Values

- **URL:** https://sarabander.github.io/sicp/html/1_002e3.xhtml#g_t1_002e3_002e4
- **Kind:** subsection
- **Parent:** §1.3

**Computational concepts:**
- procedures as returned values
- closure
- function factories

**Engineering tasks this anchor informs:**
- Build factories that close over configuration (make-reporter, make-validator)
- Avoid leaking mutable env unless assignment is deliberate

**Consult when (triggers):**
- factory
- currying
- partial application

**Related anchors:** §3.1.1, §3.2.3

---

## Chapter 2

### §2 — Building Abstractions with Data

- **URL:** https://sarabander.github.io/sicp/html/Chapter-2.xhtml#Chapter-2
- **Kind:** chapter

**Computational concepts:**
- data abstraction
- representation independence
- closure property

**Engineering tasks this anchor informs:**
- Define ADTs before picking concrete structures
- Ensure combining operations return values of the same abstract type

**Consult when (triggers):**
- new domain model
- ADT design

**Related anchors:** §2.1, §2.2

---

### §2.1 — Introduction to Data Abstraction

- **URL:** https://sarabander.github.io/sicp/html/2_002e1.xhtml#g_t2_002e1
- **Kind:** section
- **Parent:** §2

**Computational concepts:**
- data abstraction
- constructors/selectors
- contracts

**Engineering tasks this anchor informs:**
- Specify constructor/selector contracts for a new type
- Keep users on abstract operations, not concrete fields

**Consult when (triggers):**
- new type
- API for data

**Related anchors:** §2.1.2

---

### §2.1.1 — Example: Arithmetic Operations for Rational Numbers

- **URL:** https://sarabander.github.io/sicp/html/2_002e1.xhtml#g_t2_002e1_002e1
- **Kind:** subsection
- **Parent:** §2.1

**Computational concepts:**
- rational numbers
- pairs
- layered implementation

**Engineering tasks this anchor informs:**
- Model composite values as pairs with operations closed over the type
- Implement one representation, expose only make-X and selectors

**Consult when (triggers):**
- composite value type
- fractions
- pairs

**Related anchors:** §2.1.2

---

### §2.1.2 — Abstraction Barriers

- **URL:** https://sarabander.github.io/sicp/html/2_002e1.xhtml#g_t2_002e1_002e2
- **Kind:** subsection
- **Parent:** §2.1

**Computational concepts:**
- abstraction barriers
- levels of abstraction
- leaky interfaces

**Engineering tasks this anchor informs:**
- Draw barrier lines: which layer may call which selectors
- Prevent clients from reaching through to representation

**Consult when (triggers):**
- layer violation
- encapsulation audit

**Design invariants:**
- No cross-layer poking at foreign representation

**Related anchors:** §1.1.8, §2.4

---

### §2.1.3 — What Is Meant by Data?

- **URL:** https://sarabander.github.io/sicp/html/2_002e1.xhtml#g_t2_002e1_002e3
- **Kind:** subsection
- **Parent:** §2.1

**Computational concepts:**
- data as whatever satisfies contracts
- axiomatic definition
- multiple representations

**Engineering tasks this anchor informs:**
- Define data by laws (constructors/selectors equations) before storage layout
- Prove two implementations equivalent via contract laws

**Consult when (triggers):**
- interface contract
- representation swap

**Related anchors:** §2.4.1

---

### §2.1.4 — Extended Exercise: Interval Arithmetic

- **URL:** https://sarabander.github.io/sicp/html/2_002e1.xhtml#g_t2_002e1_002e4
- **Kind:** subsection
- **Parent:** §2.1

**Computational concepts:**
- interval arithmetic
- error bounds
- uncertainty

**Engineering tasks this anchor informs:**
- Propagate min/max or error intervals through computations
- Document uncertainty on outputs when inputs are approximate

**Consult when (triggers):**
- floating error
- tolerance bands
- intervals

**Related anchors:** §2.1.3

---

### §2.2 — Hierarchical Data and the Closure Property

- **URL:** https://sarabander.github.io/sicp/html/2_002e2.xhtml#g_t2_002e2
- **Kind:** section
- **Parent:** §2

**Computational concepts:**
- closure
- hierarchical data
- sequences

**Engineering tasks this anchor informs:**
- Choose list/tree APIs that close under map/filter
- Represent nested structures without special-case explosion

**Consult when (triggers):**
- nested JSON
- trees
- sequences

**Related anchors:** §2.2.1, §2.2.3

---

### §2.2.1 — Representing Sequences

- **URL:** https://sarabander.github.io/sicp/html/2_002e2.xhtml#g_t2_002e2_002e1
- **Kind:** subsection
- **Parent:** §2.2

**Computational concepts:**
- cons/list structure
- sequence operations

**Engineering tasks this anchor informs:**
- Implement list ADT with car/cdr or head/tail equivalents
- Keep list algorithms structural, not index-hacky unless needed

**Consult when (triggers):**
- linked list
- sequence ADT

**Related anchors:** §3.3.1

---

### §2.2.2 — Hierarchical Structures

- **URL:** https://sarabander.github.io/sicp/html/2_002e2.xhtml#g_t2_002e2_002e2
- **Kind:** subsection
- **Parent:** §2.2

**Computational concepts:**
- trees
- hierarchical structures
- structural recursion

**Engineering tasks this anchor informs:**
- Write tree traversals as structural recursion on type tags
- Model file systems, ASTs, org charts as hierarchical data

**Consult when (triggers):**
- AST
- tree walk
- nested structure

**Related anchors:** §2.3.4

---

### §2.2.3 — Sequences as Conventional Interfaces

- **URL:** https://sarabander.github.io/sicp/html/2_002e2.xhtml#g_t2_002e2_002e3
- **Kind:** subsection
- **Parent:** §2.2

**Computational concepts:**
- sequence as interface
- map/filter/accumulate
- pipeline style

**Engineering tasks this anchor informs:**
- Expose conventional sequence ops so clients stay at pipeline level
- Chain transformations without exposing intermediate representation

**Consult when (triggers):**
- data pipeline
- ETL
- collection API

**Related anchors:** §1.3.1, §3.5

---

### §2.2.4 — Example: A Picture Language

- **URL:** https://sarabander.github.io/sicp/html/2_002e2.xhtml#g_t2_002e2_002e4
- **Kind:** subsection
- **Parent:** §2.2

**Computational concepts:**
- DSL for pictures
- combinators
- closure in graphics

**Engineering tasks this anchor informs:**
- Build small combinator DSLs (tiling, beside, rotate) for repetitive layout
- Keep domain language expressions composable

**Consult when (triggers):**
- layout DSL
- combinator API
- picture language

**Related anchors:** §2.2

---

### §2.3 — Symbolic Data

- **URL:** https://sarabander.github.io/sicp/html/2_002e3.xhtml#g_t2_002e3
- **Kind:** section
- **Parent:** §2

**Computational concepts:**
- symbolic data
- quotation
- metalinguistic data

**Engineering tasks this anchor informs:**
- Represent formulas/rules as data for interpreters
- Separate code from quoted data explicitly

**Consult when (triggers):**
- DSL
- rules engine
- symbolic expressions

**Related anchors:** §2.3.1, §4.1.2

---

### §2.3.1 — Quotation

- **URL:** https://sarabander.github.io/sicp/html/2_002e3.xhtml#g_t2_002e3_002e1
- **Kind:** subsection
- **Parent:** §2.3

**Computational concepts:**
- quotation
- symbols
- self-describing data

**Engineering tasks this anchor informs:**
- Design AST nodes that can be inspected as data
- Avoid eval on user strings; treat quoted forms as data

**Consult when (triggers):**
- AST literals
- quoted forms
- symbols

**Related anchors:** §4.1.5

---

### §2.3.2 — Example: Symbolic Differentiation

- **URL:** https://sarabander.github.io/sicp/html/2_002e3.xhtml#g_t2_002e3_002e2
- **Kind:** subsection
- **Parent:** §2.3

**Computational concepts:**
- symbolic differentiation
- recursive data dispatch
- tagged types

**Engineering tasks this anchor informs:**
- Implement recursive functions that dispatch on expression type tags
- Extend algebraic manipulators by case, not by string hacking

**Consult when (triggers):**
- symbolic math
- CAS
- term rewriting

**Related anchors:** §2.5.3

---

### §2.3.3 — Example: Representing Sets

- **URL:** https://sarabander.github.io/sicp/html/2_002e3.xhtml#g_t2_002e3_002e3
- **Kind:** subsection
- **Parent:** §2.3

**Computational concepts:**
- set representations
- trade-offs in representations

**Engineering tasks this anchor informs:**
- Pick set representation (list/tree/btree) based on operation mix
- Benchmark operation profiles before committing

**Consult when (triggers):**
- set API
- membership
- duplicate detection

**Related anchors:** §2.4

---

### §2.3.4 — Example: Huffman Encoding Trees

- **URL:** https://sarabander.github.io/sicp/html/2_002e3.xhtml#g_t2_002e3_002e4
- **Kind:** subsection
- **Parent:** §2.3

**Computational concepts:**
- Huffman trees
- optimal codes
- greedy + tree structure

**Engineering tasks this anchor informs:**
- Build prefix codes from frequency data
- Use trees for weighted aggregation problems

**Consult when (triggers):**
- compression
- priority merge
- coding tree

**Related anchors:** §2.2.2

---

### §2.4 — Multiple Representations for Abstract Data

- **URL:** https://sarabander.github.io/sicp/html/2_002e4.xhtml#g_t2_002e4
- **Kind:** section
- **Parent:** §2

**Computational concepts:**
- multiple representations
- generic interfaces
- additivity

**Engineering tasks this anchor informs:**
- Support rectangular vs polar without case-splitting at every call site
- Route operations via generic dispatch table

**Consult when (triggers):**
- multi-representation type
- plugin types

**Related anchors:** §2.4.3, §2.5

---

### §2.4.1 — Representations for Complex Numbers

- **URL:** https://sarabander.github.io/sicp/html/2_002e4.xhtml#g_t2_002e4_002e1
- **Kind:** subsection
- **Parent:** §2.4

**Computational concepts:**
- complex numbers
- coexistence of representations

**Engineering tasks this anchor informs:**
- Implement operations that work across representations via conversion or dispatch
- Keep conversion at barriers, not scattered

**Consult when (triggers):**
- dual representation
- complex
- coordinate systems

**Related anchors:** §2.4.2

---

### §2.4.2 — Tagged data

- **URL:** https://sarabander.github.io/sicp/html/2_002e4.xhtml#g_t2_002e4_002e2
- **Kind:** subsection
- **Parent:** §2.4

**Computational concepts:**
- tagged data
- type tags
- discriminated unions

**Engineering tasks this anchor informs:**
- Attach explicit tags to values crossing generic boundaries
- Use tagged unions instead of boolean flags for variants

**Consult when (triggers):**
- variant type
- tagged union
- discriminated union

**Related anchors:** §2.4.3

---

### §2.4.3 — Data-Directed Programming and Additivity

- **URL:** https://sarabander.github.io/sicp/html/2_002e4.xhtml#g_t2_002e4_002e3
- **Kind:** subsection
- **Parent:** §2.4

**Computational concepts:**
- data-directed programming
- operation/type table
- open extension

**Engineering tasks this anchor informs:**
- Build op×type dispatch tables for extensible plugins
- Add new types/ops without editing central switch

**Consult when (triggers):**
- plugin system
- dispatch table
- open types

**Related anchors:** §2.5.1

---

### §2.5 — Systems with Generic Operations

- **URL:** https://sarabander.github.io/sicp/html/2_002e5.xhtml#g_t2_002e5
- **Kind:** section
- **Parent:** §2

**Computational concepts:**
- generic arithmetic
- coercion
- tower of types

**Engineering tasks this anchor informs:**
- Design numeric or unit systems with explicit coercion paths
- Document raising/lowering between type levels

**Consult when (triggers):**
- units
- mixed numeric types
- coercion

**Related anchors:** §2.5.2

---

### §2.5.1 — Generic Arithmetic Operations

- **URL:** https://sarabander.github.io/sicp/html/2_002e5.xhtml#g_t2_002e5_002e1
- **Kind:** subsection
- **Parent:** §2.5

**Computational concepts:**
- generic operations
- type tags
- default methods

**Engineering tasks this anchor informs:**
- Implement generic + with fallback and type-specific methods
- Centralize generic install/register API

**Consult when (triggers):**
- generic function
- multimethod sketch

**Related anchors:** §2.4.3

---

### §2.5.2 — Combining Data of Different Types

- **URL:** https://sarabander.github.io/sicp/html/2_002e5.xhtml#g_t2_002e5_002e2
- **Kind:** subsection
- **Parent:** §2.5

**Computational concepts:**
- cross-type operations
- coercion towers
- compatibility

**Engineering tasks this anchor informs:**
- Map legal operation/type pairs explicitly before runtime surprises
- Fail on unsupported mixes rather than silent cast

**Consult when (triggers):**
- mixed types
- unit conversion
- coercion graph

**Related anchors:** §2.5.1

---

### §2.5.3 — Example: Symbolic Algebra

- **URL:** https://sarabander.github.io/sicp/html/2_002e5.xhtml#g_t2_002e5_002e3
- **Kind:** subsection
- **Parent:** §2.5

**Computational concepts:**
- symbolic algebra
- rule application
- generic simplify

**Engineering tasks this anchor informs:**
- Apply rewrite rules until normal form on symbolic terms
- Keep algebra extensible via rule sets

**Consult when (triggers):**
- simplify
- rewrite rules
- symbolic engine

**Related anchors:** §2.3.2

---

## Chapter 3

### §3 — Modularity, Objects, and State

- **URL:** https://sarabander.github.io/sicp/html/Chapter-3.xhtml#Chapter-3
- **Kind:** chapter

**Computational concepts:**
- state
- modularity
- objects
- assignment costs

**Engineering tasks this anchor informs:**
- Audit where mutation enters a design
- Prefer functional core before introducing local state
- Document identity vs value for mutable objects

**Consult when (triggers):**
- stateful feature
- object model
- mutation audit

**Related anchors:** §3.1, §3.2

---

### §3.1 — Assignment and Local State

- **URL:** https://sarabander.github.io/sicp/html/3_002e1.xhtml#g_t3_002e1
- **Kind:** section
- **Parent:** §3

**Computational concepts:**
- assignment
- local state
- set!
- object identity

**Engineering tasks this anchor informs:**
- Encapsulate mutation in constructors (make-account style)
- List every mutable location before adding features

**Consult when (triggers):**
- mutable object
- setter
- account/session state

**Related anchors:** §3.1.3

---

### §3.1.1 — Local State Variables

- **URL:** https://sarabander.github.io/sicp/html/3_002e1.xhtml#g_t3_002e1_002e1
- **Kind:** subsection
- **Parent:** §3.1

**Computational concepts:**
- local state variables
- message-passing objects
- encapsulated mutation

**Engineering tasks this anchor informs:**
- Expose state only via operations (deposit/withdraw), not raw fields
- Use factory functions that return operation bundles

**Consult when (triggers):**
- OOP sketch
- account object
- encapsulated state

**Related anchors:** §3.2.3

---

### §3.1.2 — The Benefits of Introducing Assignment

- **URL:** https://sarabander.github.io/sicp/html/3_002e1.xhtml#g_t3_002e1_002e2
- **Kind:** subsection
- **Parent:** §3.1

**Computational concepts:**
- benefits of assignment
- modeling reality
- time-varying quantities

**Engineering tasks this anchor informs:**
- Justify each mutable field against modeling requirement
- Use state when the world being modeled changes over time

**Consult when (triggers):**
- session
- counter
- cache with semantics

**Related anchors:** §3.1.1

---

### §3.1.3 — The Costs of Introducing Assignment

- **URL:** https://sarabander.github.io/sicp/html/3_002e1.xhtml#g_t3_002e1_002e3
- **Kind:** subsection
- **Parent:** §3.1

**Computational concepts:**
- costs of assignment
- referential transparency loss
- aliasing
- identity

**Engineering tasks this anchor informs:**
- Trace bugs from shared mutable references and order dependence
- Avoid duplicate spawns/sessions by naming identity explicitly
- Prefer immutable values where substitution reasoning is needed

**Consult when (triggers):**
- double playback
- stale reference
- aliasing bug
- race on mutable field

**Design invariants:**
- Document who may mutate each cell; no silent shared mutation

**Related anchors:** §3.2.3, §3.4

---

### §3.2 — The Environment Model of Evaluation

- **URL:** https://sarabander.github.io/sicp/html/3_002e2.xhtml#g_t3_002e2
- **Kind:** section
- **Parent:** §3

**Computational concepts:**
- environment model
- frames
- closures

**Engineering tasks this anchor informs:**
- Draw environment diagrams for closures capturing mutable cells
- Predict variable binding from lexical scope + assignment

**Consult when (triggers):**
- closure bug
- stale closure
- wrong captured variable

**Related anchors:** §3.2.3

---

### §3.2.1 — The Rules for Evaluation

- **URL:** https://sarabander.github.io/sicp/html/3_002e2.xhtml#g_t3_002e2_002e1
- **Kind:** subsection
- **Parent:** §3.2

**Computational concepts:**
- evaluation rules with assignment
- sequencing

**Engineering tasks this anchor informs:**
- Specify evaluation order when assignments interleave with calls
- Make sequencing explicit where order matters

**Consult when (triggers):**
- evaluation order
- statement sequence

**Related anchors:** §4.1.1

---

### §3.2.2 — Applying Simple Procedures

- **URL:** https://sarabander.github.io/sicp/html/3_002e2.xhtml#g_t3_002e2_002e2
- **Kind:** subsection
- **Parent:** §3.2

**Computational concepts:**
- procedure application with environments
- parameter binding

**Engineering tasks this anchor informs:**
- Model parameter binding as fresh frame per call
- Avoid accidental shared bindings across invocations

**Consult when (triggers):**
- parameter shadowing
- call frame

**Related anchors:** §3.2.3

---

### §3.2.3 — Frames as the Repository of Local State

- **URL:** https://sarabander.github.io/sicp/html/3_002e2.xhtml#g_t3_002e2_002e3
- **Kind:** subsection
- **Parent:** §3.2

**Computational concepts:**
- frames as local state store
- closure captures frame

**Engineering tasks this anchor informs:**
- Map instance fields to environment frames mentally
- Fix bugs where two objects share a frame/binding accidentally

**Consult when (triggers):**
- per-instance state
- closure over loop var
- shared binding bug

**Related anchors:** §3.1.1, §3.1.3

---

### §3.2.4 — Internal Definitions

- **URL:** https://sarabander.github.io/sicp/html/3_002e2.xhtml#g_t3_002e2_002e4
- **Kind:** subsection
- **Parent:** §3.2

**Computational concepts:**
- internal definitions
- sequential scan
- name hoisting issues

**Engineering tasks this anchor informs:**
- Order internal definitions so names exist before use
- Mirror let/const temporal dead zone discipline in other languages

**Consult when (triggers):**
- internal def
- forward reference
- TDZ

**Related anchors:** §4.1.6

---

### §3.3 — Modeling with Mutable Data

- **URL:** https://sarabander.github.io/sicp/html/3_002e3.xhtml#g_t3_002e3
- **Kind:** section
- **Parent:** §3

**Computational concepts:**
- mutable data structures
- queues
- tables
- simulation

**Engineering tasks this anchor informs:**
- Implement mutable structures with explicit mutators and invariants
- Use queues for producer/consumer buffering with clear front/rear

**Consult when (triggers):**
- queue
- mutable graph
- simulator

**Related anchors:** §3.3.2

---

### §3.3.1 — Mutable List Structure

- **URL:** https://sarabander.github.io/sicp/html/3_002e3.xhtml#g_t3_002e3_002e1
- **Kind:** subsection
- **Parent:** §3.3

**Computational concepts:**
- mutable pairs
- list mutation
- sharing structure

**Engineering tasks this anchor informs:**
- Detect accidental list sharing via set-cdr!
- Document which list spines may be shared

**Consult when (triggers):**
- in-place list edit
- shared tail
- mutation on list

**Related anchors:** §3.1.3

---

### §3.3.2 — Representing Queues

- **URL:** https://sarabander.github.io/sicp/html/3_002e3.xhtml#g_t3_002e3_002e2
- **Kind:** subsection
- **Parent:** §3.3

**Computational concepts:**
- queues
- FIFO invariants
- mutable front/rear

**Engineering tasks this anchor informs:**
- Implement FIFO with O(1) enqueue/dequeue and explicit invariants
- Use queues for job buffers, audio chunks, event pipes

**Consult when (triggers):**
- job queue
- buffer
- FIFO
- work backlog

**Related anchors:** §3.3.1

---

### §3.3.3 — Representing Tables

- **URL:** https://sarabander.github.io/sicp/html/3_002e3.xhtml#g_t3_002e3_002e3
- **Kind:** subsection
- **Parent:** §3.3

**Computational concepts:**
- one-dimensional tables
- key lookup
- mutable association

**Engineering tasks this anchor informs:**
- Build key→value tables with get/put discipline
- Namespace table keys to avoid collisions

**Consult when (triggers):**
- lookup table
- registry
- association list

**Related anchors:** §2.4.3

---

### §3.3.4 — A Simulator for Digital Circuits

- **URL:** https://sarabander.github.io/sicp/html/3_002e3.xhtml#g_t3_002e3_002e4
- **Kind:** subsection
- **Parent:** §3.3

**Computational concepts:**
- digital simulation
- wires
- agenda
- propagate signals

**Engineering tasks this anchor informs:**
- Model event-driven systems with signal propagation and gates
- Schedule actions on simulated time/agenda

**Consult when (triggers):**
- simulation
- circuit
- event propagation

**Related anchors:** §3.3.5

---

### §3.3.5 — Propagation of Constraints

- **URL:** https://sarabander.github.io/sicp/html/3_002e3.xhtml#g_t3_002e3_002e5
- **Kind:** subsection
- **Parent:** §3.3

**Computational concepts:**
- constraint propagation
- nondirectional dependencies
- multi-way relations

**Engineering tasks this anchor informs:**
- Express relations where no variable is privileged as input
- Propagate constraints until network settles

**Consult when (triggers):**
- spreadsheet-like
- constraints
- reactive sync

**Related anchors:** §3.3.4

---

### §3.4 — Concurrency: Time Is of the Essence

- **URL:** https://sarabander.github.io/sicp/html/3_002e4.xhtml#g_t3_002e4
- **Kind:** section
- **Parent:** §3

**Computational concepts:**
- concurrency
- nondeterministic interleaving
- synchronization

**Engineering tasks this anchor informs:**
- Identify races from interleaved operations on shared state
- Serialize access or use transactional boundaries

**Consult when (triggers):**
- async
- threads
- parallel
- race

**Related anchors:** §3.4.2, §3.1.3

---

### §3.4.1 — The Nature of Time in Concurrent Systems

- **URL:** https://sarabander.github.io/sicp/html/3_002e4.xhtml#g_t3_002e4_002e1
- **Kind:** subsection
- **Parent:** §3.4

**Computational concepts:**
- parallelism vs concurrency
- time ordering
- interleaving

**Engineering tasks this anchor informs:**
- Assume arbitrary interleaving when reasoning about correctness
- Reproduce Heisenbug scenarios with deliberate yield points

**Consult when (triggers):**
- flaky test
- intermittent bug
- async ordering

**Related anchors:** §3.4.2

---

### §3.4.2 — Mechanisms for Controlling Concurrency

- **URL:** https://sarabander.github.io/sicp/html/3_002e4.xhtml#g_t3_002e4_002e2
- **Kind:** subsection
- **Parent:** §3.4

**Computational concepts:**
- mutex
- serialization
- compare-and-set patterns

**Engineering tasks this anchor informs:**
- Guard shared mutable resources with explicit serializers
- Minimize critical sections; document lock order

**Consult when (triggers):**
- lock
- mutex
- semaphore
- atomic

**Related anchors:** §3.1.3

---

### §3.5 — Streams

- **URL:** https://sarabander.github.io/sicp/html/3_002e5.xhtml#g_t3_002e5
- **Kind:** section
- **Parent:** §3

**Computational concepts:**
- streams
- delayed evaluation
- functional modularity vs objects

**Engineering tasks this anchor informs:**
- Represent infinite or lazy sequences without forcing full materialization
- Choose stream style vs object style for modularity

**Consult when (triggers):**
- lazy list
- infinite sequence
- streaming

**Related anchors:** §4.2, §3.5.5

---

### §3.5.1 — Streams Are Delayed Lists

- **URL:** https://sarabander.github.io/sicp/html/3_002e5.xhtml#g_t3_002e5_002e1
- **Kind:** subsection
- **Parent:** §3.5

**Computational concepts:**
- delayed cons
- memoized promises

**Engineering tasks this anchor informs:**
- Implement lazy tails with force/memoize once semantics
- Avoid re-computation on repeated stream access

**Consult when (triggers):**
- lazy tail
- promise
- memoized delay

**Related anchors:** §4.2.2

---

### §3.5.2 — Infinite Streams

- **URL:** https://sarabander.github.io/sicp/html/3_002e5.xhtml#g_t3_002e5_002e2
- **Kind:** subsection
- **Parent:** §3.5

**Computational concepts:**
- infinite streams
- integers-from
- lazy map/filter

**Engineering tasks this anchor informs:**
- Generate unbounded streams with take/drop client control
- Never evaluate entire infinite stream in consumer

**Consult when (triggers):**
- infinite iterator
- lazy range
- stream take

**Related anchors:** §3.5.1

---

### §3.5.3 — Exploiting the Stream Paradigm

- **URL:** https://sarabander.github.io/sicp/html/3_002e5.xhtml#g_t3_002e5_002e3
- **Kind:** subsection
- **Parent:** §3.5

**Computational concepts:**
- stream paradigm
- signal processing style

**Engineering tasks this anchor informs:**
- Wire stream operators (map/filter/accumulate) for audio/event pipelines
- Keep stream processing stateless between stages where possible

**Consult when (triggers):**
- stream pipeline
- signal chain
- TTS chunk stream

**Related anchors:** §2.2.3

---

### §3.5.4 — Streams and Delayed Evaluation

- **URL:** https://sarabander.github.io/sicp/html/3_002e5.xhtml#g_t3_002e5_002e4
- **Kind:** subsection
- **Parent:** §3.5

**Computational concepts:**
- delay vs lazy evaluation pitfalls
- strictness points

**Engineering tasks this anchor informs:**
- Mark strictness boundaries where delay must be forced
- Prevent holding references that pin huge thunks

**Consult when (triggers):**
- memory leak thunk
- accidental strict eval

**Related anchors:** §4.2.1

---

### §3.5.5 — Modularity of Functional Programs and Modularity of Objects

- **URL:** https://sarabander.github.io/sicp/html/3_002e5.xhtml#g_t3_002e5_002e5
- **Kind:** subsection
- **Parent:** §3.5

**Computational concepts:**
- functional modularity vs object modularity
- time and state in objects

**Engineering tasks this anchor informs:**
- Choose object model when time-sequenced state is essential
- Choose functional streams when transformation pipeline dominates

**Consult when (triggers):**
- architecture choice
- state vs pipeline

**Related anchors:** §3.1, §3.5

---

## Chapter 4

### §4 — Metalinguistic Abstraction

- **URL:** https://sarabander.github.io/sicp/html/Chapter-4.xhtml#Chapter-4
- **Kind:** chapter

**Computational concepts:**
- metalinguistic abstraction
- interpreters
- embedded languages

**Engineering tasks this anchor informs:**
- Build eval/apply loop before features
- Treat programs as data when building tools
- Separate syntax analysis from execution

**Consult when (triggers):**
- interpreter
- DSL
- eval
- meta-circular

**Related anchors:** §4.1

---

### §4.1 — The Metacircular Evaluator

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1
- **Kind:** section
- **Parent:** §4

**Computational concepts:**
- metacircular evaluator
- eval/apply
- special forms
- environments

**Engineering tasks this anchor informs:**
- Implement eval/apply mutual recursion for a host or embedded language
- Represent environments as frame chains

**Consult when (triggers):**
- MCE
- eval apply
- interpreter core

**Related anchors:** §4.1.1, §5.4

---

### §4.1.1 — The Core of the Evaluator

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1_002e1
- **Kind:** subsection
- **Parent:** §4.1

**Computational concepts:**
- eval/apply core
- clauses for each syntactic form

**Engineering tasks this anchor informs:**
- Write one eval case per syntactic form, one apply case per call type
- Keep eval/apply the only mutual recursion hub

**Consult when (triggers):**
- interpreter skeleton
- eval dispatch

**Related anchors:** §5.4.1

---

### §4.1.2 — Representing Expressions

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1_002e2
- **Kind:** subsection
- **Parent:** §4.1

**Computational concepts:**
- expression AST
- quotation
- list structure as programs

**Engineering tasks this anchor informs:**
- Define AST constructors/predicates for all surface forms
- Serialize/deserialize programs as s-expressions or JSON isomorphs

**Consult when (triggers):**
- AST
- parse tree
- quoted program

**Related anchors:** §2.3.1

---

### §4.1.3 — Evaluator Data Structures

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1_002e3
- **Kind:** subsection
- **Parent:** §4.1

**Computational concepts:**
- environment frames
- lookup/set!
- procedure objects

**Engineering tasks this anchor informs:**
- Implement frame chains with define/lookup/set
- Represent procedures as env+params+body triples

**Consult when (triggers):**
- runtime env
- closure representation

**Related anchors:** §3.2.3

---

### §4.1.4 — Running the Evaluator as a Program

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1_002e4
- **Kind:** subsection
- **Parent:** §4.1

**Computational concepts:**
- REPL driver
- read-eval-print loop

**Engineering tasks this anchor informs:**
- Wrap evaluator in driver loop for interactive tooling
- Log each read/eval/print cycle for agent REPLs

**Consult when (triggers):**
- REPL
- interactive tool
- agent loop

**Related anchors:** §1.1.3

---

### §4.1.5 — Data as Programs

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1_002e5
- **Kind:** subsection
- **Parent:** §4.1

**Computational concepts:**
- programs as data
- homogeneous lists
- code generation

**Engineering tasks this anchor informs:**
- Generate code from templates stored as data
- Use quasiquote-style builders for macros/codegen

**Consult when (triggers):**
- codegen
- macro
- programs as data

**Related anchors:** §2.3.1

---

### §4.1.6 — Internal Definitions

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1_002e6
- **Kind:** subsection
- **Parent:** §4.1

**Computational concepts:**
- internal definitions
- scan-out definitions
- simultaneous binding

**Engineering tasks this anchor informs:**
- Transform internal defs so names are bound before body execution
- Fix letrec/TDZ analogs in hand-rolled interpreters

**Consult when (triggers):**
- letrec
- forward def
- internal define

**Related anchors:** §3.2.4

---

### §4.1.7 — Separating Syntactic Analysis from Execution

- **URL:** https://sarabander.github.io/sicp/html/4_002e1.xhtml#g_t4_002e1_002e7
- **Kind:** subsection
- **Parent:** §4.1

**Computational concepts:**
- syntax analysis separate from execution
- compiler front-end

**Engineering tasks this anchor informs:**
- Split parse → AST → eval phases in tools
- Cache analyzed AST instead of re-parsing

**Consult when (triggers):**
- parser pipeline
- compile phase

**Related anchors:** §5.5.1

---

### §4.2 — Variations on a Scheme — Lazy Evaluation

- **URL:** https://sarabander.github.io/sicp/html/4_002e2.xhtml#g_t4_002e2
- **Kind:** section
- **Parent:** §4

**Computational concepts:**
- lazy evaluation
- normal vs applicative order
- thunks

**Engineering tasks this anchor informs:**
- Choose lazy vs strict evaluation policy per binding form
- Implement delayed arguments with thunk + force

**Consult when (triggers):**
- lazy eval
- thunk
- call-by-need

**Related anchors:** §3.5, §4.2.1

---

### §4.2.1 — Normal Order and Applicative Order

- **URL:** https://sarabander.github.io/sicp/html/4_002e2.xhtml#g_t4_002e2_002e1
- **Kind:** subsection
- **Parent:** §4.2

**Computational concepts:**
- normal order
- applicative order
- strictness

**Engineering tasks this anchor informs:**
- Document whether arguments evaluate before call
- Detect non-termination from unnecessary strictness

**Consult when (triggers):**
- evaluation strategy
- strictness analysis

**Related anchors:** §1.1.5

---

### §4.2.2 — An Interpreter with Lazy Evaluation

- **URL:** https://sarabander.github.io/sicp/html/4_002e2.xhtml#g_t4_002e2_002e2
- **Kind:** subsection
- **Parent:** §4.2

**Computational concepts:**
- lazy interpreter
- delayed arguments
- memoized thunks

**Engineering tasks this anchor informs:**
- Extend evaluator with delay/force primitives
- Memoize forced thunks for call-by-need

**Consult when (triggers):**
- lazy interpreter
- promise in eval

**Related anchors:** §3.5.1

---

### §4.2.3 — Streams as Lazy Lists

- **URL:** https://sarabander.github.io/sicp/html/4_002e2.xhtml#g_t4_002e2_002e3
- **Kind:** subsection
- **Parent:** §4.2

**Computational concepts:**
- streams from lazy lists
- delay/stream ADT

**Engineering tasks this anchor informs:**
- Implement stream ADT atop lazy list machinery
- Share stream utilities between Ch3 and Ch4 evaluators

**Consult when (triggers):**
- stream ADT in interpreter

**Related anchors:** §3.5.1

---

### §4.3 — Variations on a Scheme — Nondeterministic Computing

- **URL:** https://sarabander.github.io/sicp/html/4_002e3.xhtml#g_t4_002e3
- **Kind:** section
- **Parent:** §4

**Computational concepts:**
- nondeterministic computing
- amb
- search
- backtracking

**Engineering tasks this anchor informs:**
- Model search problems with try/fail/backtrack
- Separate nondeterministic search from deterministic validation

**Consult when (triggers):**
- search
- backtrack
- SAT sketch
- puzzle solver

**Related anchors:** §4.3.1

---

### §4.3.1 — Amb and Search

- **URL:** https://sarabander.github.io/sicp/html/4_002e3.xhtml#g_t4_002e3_002e1
- **Kind:** subsection
- **Parent:** §4.3

**Computational concepts:**
- amb
- failure continuation
- depth-first search

**Engineering tasks this anchor informs:**
- Implement amb/fail with continuation stack
- Prune search branches early with constraints

**Consult when (triggers):**
- backtracking
- amb
- DFS search

**Related anchors:** §4.3.3

---

### §4.3.2 — Examples of Nondeterministic Programs

- **URL:** https://sarabander.github.io/sicp/html/4_002e3.xhtml#g_t4_002e3_002e2
- **Kind:** subsection
- **Parent:** §4.3

**Computational concepts:**
- nondeterministic examples
- generate and test

**Engineering tasks this anchor informs:**
- Structure solvers as generate candidates + test constraints
- Keep generators pure where possible

**Consult when (triggers):**
- generate and test
- puzzle
- scheduling search

**Related anchors:** §4.3.1

---

### §4.3.3 — Implementing the Amb Evaluator

- **URL:** https://sarabander.github.io/sicp/html/4_002e3.xhtml#g_t4_002e3_002e3
- **Kind:** subsection
- **Parent:** §4.3

**Computational concepts:**
- amb evaluator implementation
- driver with retry

**Engineering tasks this anchor informs:**
- Build evaluator driver that retries on failure
- Surface all solutions vs first solution as policy

**Consult when (triggers):**
- all-solutions
- retry loop in interpreter

**Related anchors:** §4.3.1

---

### §4.4 — Logic Programming

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4
- **Kind:** section
- **Parent:** §4

**Computational concepts:**
- logic programming
- facts/rules
- queries
- unification

**Engineering tasks this anchor informs:**
- Represent knowledge as facts + inference rules
- Answer queries via unification and backtracking

**Consult when (triggers):**
- rules engine
- prolog-like
- logic queries

**Related anchors:** §4.4.4

---

### §4.4.1 — Deductive Information Retrieval

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e1
- **Kind:** subsection
- **Parent:** §4.4

**Computational concepts:**
- deductive retrieval
- pattern-directed inference

**Engineering tasks this anchor informs:**
- Index facts for pattern lookup
- Treat queries as goals to prove

**Consult when (triggers):**
- knowledge base
- query API

**Related anchors:** §4.4.4.3

---

### §4.4.2 — How the Query System Works

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e2
- **Kind:** subsection
- **Parent:** §4.4

**Computational concepts:**
- query system architecture
- unify/backtrack overview

**Engineering tasks this anchor informs:**
- Sketch query processor: parse → unify → extend frame → backtrack
- Document query language semantics before coding

**Consult when (triggers):**
- query planner
- logic layer design

**Related anchors:** §4.4.4

---

### §4.4.3 — Is Logic Programming Mathematical Logic?

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e3
- **Kind:** subsection
- **Parent:** §4.4

**Computational concepts:**
- logic vs mathematical logic
- limitations
- not general theorem proving

**Engineering tasks this anchor informs:**
- Set expectations: Horn clauses, not arbitrary first-order proofs
- Avoid promising completeness where system is restricted

**Consult when (triggers):**
- logic programming scope
- capability doc

**Related anchors:** §4.4.4

---

### §4.4.4 — Implementing the Query System

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4
- **Kind:** subsection
- **Parent:** §4.4

**Computational concepts:**
- query system implementation
- frames
- streams of results

**Engineering tasks this anchor informs:**
- Orchestrate driver + evaluator + DB + unifier modules
- Stream solutions instead of materializing all answers

**Consult when (triggers):**
- implement query engine

**Related anchors:** §4.4.4.1

---

### §4.4.4.1 — The Driver Loop and Instantiation

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e1
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- driver loop
- instantiation
- query/process

**Engineering tasks this anchor informs:**
- Implement read-query/print-answer driver with backtracking retry
- Instantiate query variables in answer display

**Consult when (triggers):**
- query REPL
- solution printer

**Related anchors:** §4.1.4

---

### §4.4.4.2 — The Evaluator

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e2
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- query evaluator
- and/or/not
- laziness in conjunction

**Engineering tasks this anchor informs:**
- Evaluate and/or/not with stream-producing conjunctions
- Short-circuit using stream emptiness

**Consult when (triggers):**
- query eval
- conj/disj

**Related anchors:** §4.4.4.6

---

### §4.4.4.3 — Finding Assertions by Pattern Matching

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e3
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- pattern matching assertions
- unify on database lookup

**Engineering tasks this anchor informs:**
- Match query patterns against stored assertions
- Return frames extending bindings

**Consult when (triggers):**
- pattern match DB
- fact lookup

**Related anchors:** §4.4.4.4

---

### §4.4.4.4 — Rules and Unification

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e4
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- rules
- unification
- apply bindings

**Engineering tasks this anchor informs:**
- Implement unify for variables, pairs, constants
- Apply rules by unifying conclusion with goal

**Consult when (triggers):**
- unifier
- rule engine

**Related anchors:** §2.4.3

---

### §4.4.4.5 — Maintaining the Data Base

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e5
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- assertion database
- assert!/query

**Engineering tasks this anchor informs:**
- Maintain fact store with indexing by predicate
- Separate extension (assert) from query path

**Consult when (triggers):**
- fact store
- KB insert

**Related anchors:** §4.4.4.3

---

### §4.4.4.6 — Stream Operations

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e6
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- stream operations in query engine
- delayed disjunction

**Engineering tasks this anchor informs:**
- Use stream-of-frames to represent partial solutions
- Interleave stream branches for fair search where needed

**Consult when (triggers):**
- lazy OR
- frame stream

**Related anchors:** §3.5

---

### §4.4.4.7 — Query Syntax Procedures

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e7
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- query syntax procedures
- parse query micro-language

**Engineering tasks this anchor informs:**
- Parse query DSL into internal form before eval
- Keep syntax procedures separate from semantics

**Consult when (triggers):**
- query parser
- DSL parse

**Related anchors:** §4.1.7

---

### §4.4.4.8 — Frames and Bindings

- **URL:** https://sarabander.github.io/sicp/html/4_002e4.xhtml#g_t4_002e4_002e4_002e8
- **Kind:** subsubsection
- **Parent:** §4.4.4

**Computational concepts:**
- frames
- bindings
- variable association lists

**Engineering tasks this anchor informs:**
- Represent frames as alists of var→value with lexical chaining
- Copy/extend frames on new bindings

**Consult when (triggers):**
- binding frame
- environment in logic engine

**Related anchors:** §3.2.3, §4.1.3

---

## Chapter 5

### §5 — Computing with Register Machines

- **URL:** https://sarabander.github.io/sicp/html/Chapter-5.xhtml#Chapter-5
- **Kind:** chapter

**Computational concepts:**
- register machines
- low-level control
- compilation
- GC

**Engineering tasks this anchor informs:**
- Express critical control paths as explicit state machines
- Relate high-level constructs to register/stack implementations
- Plan memory lifecycle for long-running processes

**Consult when (triggers):**
- performance critical path
- runtime design
- VM sketch

**Related anchors:** §5.4, §5.5

---

### §5.1 — Designing Register Machines

- **URL:** https://sarabander.github.io/sicp/html/5_002e1.xhtml#g_t5_002e1
- **Kind:** section
- **Parent:** §5

**Computational concepts:**
- register machine language
- controller/data paths

**Engineering tasks this anchor informs:**
- Describe algorithms as labeled instruction sequences
- Factor controller from data paths mentally

**Consult when (triggers):**
- state machine codegen
- microcode

**Related anchors:** §5.4

---

### §5.1.1 — A Language for Describing Register Machines

- **URL:** https://sarabander.github.io/sicp/html/5_002e1.xhtml#g_t5_002e1_002e1
- **Kind:** subsection
- **Parent:** §5.1

**Computational concepts:**
- register machine syntax
- assign/test/goto

**Engineering tasks this anchor informs:**
- Write pseudo-assembly for hot paths before optimizing code
- Use assign/test/goto discipline in docs for tricky control

**Consult when (triggers):**
- pseudo-asm
- control flow doc

**Related anchors:** §5.1.5

---

### §5.1.2 — Abstraction in Machine Design

- **URL:** https://sarabander.github.io/sicp/html/5_002e1.xhtml#g_t5_002e1_002e2
- **Kind:** subsection
- **Parent:** §5.1

**Computational concepts:**
- abstraction in machine design
- subroutines at machine level

**Engineering tasks this anchor informs:**
- Name machine subroutines for reusable control patterns
- Hide data-path details behind controller calls

**Consult when (triggers):**
- microcode subroutine
- control abstraction

**Related anchors:** §5.1.3

---

### §5.1.3 — Subroutines

- **URL:** https://sarabander.github.io/sicp/html/5_002e1.xhtml#g_t5_002e1_002e3
- **Kind:** subsection
- **Parent:** §5.1

**Computational concepts:**
- subroutines
- return addresses
- link registers

**Engineering tasks this anchor informs:**
- Model call/return with explicit save-restore of continue registers
- Mirror this when implementing trampolines

**Consult when (triggers):**
- trampoline
- callback return
- subroutine

**Related anchors:** §5.1.4

---

### §5.1.4 — Using a Stack to Implement Recursion

- **URL:** https://sarabander.github.io/sicp/html/5_002e1.xhtml#g_t5_002e1_002e4
- **Kind:** subsection
- **Parent:** §5.1

**Computational concepts:**
- stack for recursion
- save restore registers

**Engineering tasks this anchor informs:**
- Implement recursive procedures with explicit stack frames
- Map language call stack to save/restore pattern

**Consult when (triggers):**
- explicit stack
- recursive VM

**Related anchors:** §5.4.2

---

### §5.1.5 — Instruction Summary

- **URL:** https://sarabander.github.io/sicp/html/5_002e1.xhtml#g_t5_002e1_002e5
- **Kind:** subsection
- **Parent:** §5.1

**Computational concepts:**
- instruction set summary
- machine primitives

**Engineering tasks this anchor informs:**
- Keep machine primitive set minimal and orthogonal
- Document instruction semantics table for simulator

**Consult when (triggers):**
- ISA summary
- opcode table

**Related anchors:** §5.2

---

### §5.2 — A Register-Machine Simulator

- **URL:** https://sarabander.github.io/sicp/html/5_002e2.xhtml#g_t5_002e2
- **Kind:** section
- **Parent:** §5

**Computational concepts:**
- simulator
- assembler
- instrumentation

**Engineering tasks this anchor informs:**
- Simulate register machine before hardware/emulator commit
- Measure steps via simulator counters

**Consult when (triggers):**
- simulator
- step count
- machine test

**Related anchors:** §5.2.4

---

### §5.2.1 — The Machine Model

- **URL:** https://sarabander.github.io/sicp/html/5_002e2.xhtml#g_t5_002e2_002e1
- **Kind:** subsection
- **Parent:** §5.2

**Computational concepts:**
- machine model
- registers stacks
- PC

**Engineering tasks this anchor informs:**
- Implement register file + PC + flag state for tooling
- Single-step execution API for debugging

**Consult when (triggers):**
- VM state
- step debugger

**Related anchors:** §5.4

---

### §5.2.2 — The Assembler

- **URL:** https://sarabander.github.io/sicp/html/5_002e2.xhtml#g_t5_002e2_002e2
- **Kind:** subsection
- **Parent:** §5.2

**Computational concepts:**
- assembler
- labels
- instruction expansion

**Engineering tasks this anchor informs:**
- Two-pass assemble: collect labels then emit code
- Support symbolic labels in hand-written machine code

**Consult when (triggers):**
- assembler
- label resolution

**Related anchors:** §5.5.1

---

### §5.2.3 — Generating Execution Procedures for Instructions

- **URL:** https://sarabander.github.io/sicp/html/5_002e2.xhtml#g_t5_002e2_002e3
- **Kind:** subsection
- **Parent:** §5.2

**Computational concepts:**
- execute instruction templates
- dispatch on opcode

**Engineering tasks this anchor informs:**
- Generate execute procedures per opcode from declarative spec
- Table-driven instruction implementation

**Consult when (triggers):**
- opcode dispatch
- interpreter table

**Related anchors:** §4.1.1

---

### §5.2.4 — Monitoring Machine Performance

- **URL:** https://sarabander.github.io/sicp/html/5_002e2.xhtml#g_t5_002e2_002e4
- **Kind:** subsection
- **Parent:** §5.2

**Computational concepts:**
- performance monitoring
- instruction counting

**Engineering tasks this anchor informs:**
- Instrument hot loops with instruction/step counters
- Compare algorithms by simulated cost before profiling prod

**Consult when (triggers):**
- benchmark harness
- instruction count

**Related anchors:** §1.2.3

---

### §5.3 — Storage Allocation and Garbage Collection

- **URL:** https://sarabander.github.io/sicp/html/5_002e3.xhtml#g_t5_002e3
- **Kind:** section
- **Parent:** §5

**Computational concepts:**
- memory allocation
- garbage collection
- heap

**Engineering tasks this anchor informs:**
- Plan object lifetime and collection strategy for long-running agents
- Use vector-like memory model for uniform pointers

**Consult when (triggers):**
- memory leak
- GC
- heap design

**Related anchors:** §5.3.2

---

### §5.3.1 — Memory as Vectors

- **URL:** https://sarabander.github.io/sicp/html/5_002e3.xhtml#g_t5_002e3_002e1
- **Kind:** subsection
- **Parent:** §5.3

**Computational concepts:**
- memory as vectors
- typed pointers
- index addressing

**Engineering tasks this anchor informs:**
- Represent heap as integer-indexed vector with tag bits
- Centralize pointer arithmetic in one module

**Consult when (triggers):**
- arena
- blob heap
- pointer index

**Related anchors:** §5.3.2

---

### §5.3.2 — Maintaining the Illusion of Infinite Memory

- **URL:** https://sarabander.github.io/sicp/html/5_002e3.xhtml#g_t5_002e3_002e2
- **Kind:** subsection
- **Parent:** §5.3

**Computational concepts:**
- stop-and-copy GC
- infinite memory illusion
- root tracing

**Engineering tasks this anchor informs:**
- Identify GC roots (stacks, globals, registers)
- Implement copy GC or reference counting policy explicitly

**Consult when (triggers):**
- GC design
- memory pressure
- root set

**Related anchors:** §3.3.1

---

### §5.4 — The Explicit-Control Evaluator

- **URL:** https://sarabander.github.io/sicp/html/5_002e4.xhtml#g_t5_002e4
- **Kind:** section
- **Parent:** §5

**Computational concepts:**
- explicit-control evaluator
- register machine eval

**Engineering tasks this anchor informs:**
- Translate eval/apply into register machine with explicit continuations
- Preserve tail-call behavior in low-level design

**Consult when (triggers):**
- compile eval
- explicit eval VM

**Related anchors:** §4.1, §5.5

---

### §5.4.1 — The Core of the Explicit-Control Evaluator

- **URL:** https://sarabander.github.io/sicp/html/5_002e4.xhtml#g_t5_002e4_002e1
- **Kind:** subsection
- **Parent:** §5.4

**Computational concepts:**
- explicit eval/apply loops
- continuations as registers

**Engineering tasks this anchor informs:**
- Name continue registers for each eval/apply return point
- Document continuation-passing structure in eval

**Consult when (triggers):**
- CPS
- continue register
- low-level eval

**Related anchors:** §4.1.1

---

### §5.4.2 — Sequence Evaluation and Tail Recursion

- **URL:** https://sarabander.github.io/sicp/html/5_002e4.xhtml#g_t5_002e4_002e2
- **Kind:** subsection
- **Parent:** §5.4

**Computational concepts:**
- tail recursion
- tail calls without stack growth

**Engineering tasks this anchor informs:**
- Implement tail-call optimization in interpreters and VMs
- Rewrite mutual recursion to tail form when stack bounded

**Consult when (triggers):**
- TCO
- stack overflow recursion
- tail call

**Related anchors:** §1.2.1

---

### §5.4.3 — Conditionals, Assignments, and Definitions

- **URL:** https://sarabander.github.io/sicp/html/5_002e4.xhtml#g_t5_002e4_002e3
- **Kind:** subsection
- **Parent:** §5.4

**Computational concepts:**
- assignments definitions in explicit evaluator
- set! paths

**Engineering tasks this anchor informs:**
- Wire assignment/definition to environment mutation in VM
- Keep assign path separate from apply path

**Consult when (triggers):**
- VM assignment
- store opcode

**Related anchors:** §3.1

---

### §5.4.4 — Running the Evaluator

- **URL:** https://sarabander.github.io/sicp/html/5_002e4.xhtml#g_t5_002e4_002e4
- **Kind:** subsection
- **Parent:** §5.4

**Computational concepts:**
- running explicit evaluator
- global machine

**Engineering tasks this anchor informs:**
- Bootstrap machine with install primitives + top-level driver
- Integration test full programs on register simulator

**Consult when (triggers):**
- run VM
- integration eval

**Related anchors:** §4.1.4

---

### §5.5 — Compilation

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5
- **Kind:** section
- **Parent:** §5

**Computational concepts:**
- compilation
- linking
- lexical addresses

**Engineering tasks this anchor informs:**
- Compile hot paths instead of interpreting when cost matters
- Preserve semantics across compile/link stages

**Consult when (triggers):**
- compiler
- bytecode
- AOT

**Related anchors:** §4.1.7

---

### §5.5.1 — Structure of the Compiler

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5_002e1
- **Kind:** subsection
- **Parent:** §5.5

**Computational concepts:**
- compiler structure
- front/middle/back
- instruction sequences

**Engineering tasks this anchor informs:**
- Split compile into translate → link → install phases
- Represent output as composable instruction sequences

**Consult when (triggers):**
- compiler pipeline
- codegen phases

**Related anchors:** §4.1.7

---

### §5.5.2 — Compiling Expressions

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5_002e2
- **Kind:** subsection
- **Parent:** §5.5

**Computational concepts:**
- compiling expressions
- target registers
- tail-preserving compile

**Engineering tasks this anchor informs:**
- Compile each expr form to register-targeting code
- Preserve tail position when compiling calls

**Consult when (triggers):**
- expr codegen
- register target

**Related anchors:** §5.5.3

---

### §5.5.3 — Compiling Combinations

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5_002e3
- **Kind:** subsection
- **Parent:** §5.5

**Computational concepts:**
- compiling combinations
- argument evaluation order
- apply linkage

**Engineering tasks this anchor informs:**
- Compile call sequences with explicit eval-args + apply glue
- Document evaluation order in compiled code

**Consult when (triggers):**
- call codegen
- apply linkage

**Related anchors:** §5.5.2

---

### §5.5.4 — Combining Instruction Sequences

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5_002e4
- **Kind:** subsection
- **Parent:** §5.5

**Computational concepts:**
- linking instruction sequences
- append/merge seq

**Engineering tasks this anchor informs:**
- Provide append-seq that preserves labels and linkage
- Compose compiler outputs without manual patch

**Consult when (triggers):**
- linker
- seq append
- label fixup

**Related anchors:** §5.2.2

---

### §5.5.5 — An Example of Compiled Code

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5_002e5
- **Kind:** subsection
- **Parent:** §5.5

**Computational concepts:**
- compiled code example
- walkthrough

**Engineering tasks this anchor informs:**
- Maintain one annotated compile example in docs for onboarding
- Diff compiled output when codegen changes

**Consult when (triggers):**
- compiler regression
- example trace

**Related anchors:** §5.5.2

---

### §5.5.6 — Lexical Addressing

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5_002e6
- **Kind:** subsection
- **Parent:** §5.5

**Computational concepts:**
- lexical addressing
- frame pointers
- static distances

**Engineering tasks this anchor informs:**
- Resolve variables to frame index + displacement in compiler
- Eliminate runtime name lookup in compiled code

**Consult when (triggers):**
- lexical address
- closure compile
- static upvalue

**Related anchors:** §3.2.3

---

### §5.5.7 — Interfacing Compiled Code to the Evaluator

- **URL:** https://sarabander.github.io/sicp/html/5_002e5.xhtml#g_t5_002e5_002e7
- **Kind:** subsection
- **Parent:** §5.5

**Computational concepts:**
- compiled + interpreted interop
- apply compiled procedure

**Engineering tasks this anchor informs:**
- Define calling convention between compiled and interpreted code
- Install compiled procedures into same environment model

**Consult when (triggers):**
- FFI to VM
- mixed mode
- compiled primitive install

**Related anchors:** §5.4.4

---

