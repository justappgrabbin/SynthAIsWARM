# Original donor handoff for Synthia Experimental Lab

This branch preserves the AI Studio lab at its original commit and adds real source donors, not a replacement architecture. No app engine has been rewritten or integrated in this branch. Archive bodies are byte-preserved; large ones are stored in ordered raw binary parts to avoid transfer limits.

## Materialize

From the repository root:
```sh
python3 donors/prepare-donors.py --verify-only
python3 donors/prepare-donors.py
# For complete pinned Generative Address, Autoassembler, language contact and ephemeris source trees:
python3 donors/prepare-donors.py --upstream
```
Use `--only 'synthia_lean_v64.zip'` (repeat for other archives) to limit extraction. The script verifies the original Git blob hash before extraction and does not install dependencies, run donor code, or overwrite extracted directories. Treat independently preserved versions as separate sources; do not collapse them or flatten lineage.

## Source entrypoints

- Exact V64 Lean: `materialized/synthia_lean_v64/lean/synthia/`, especially `hexagram.js`, `address.js`, `organism_swarm.js`, `kernel/`, `statespace.js`, and `living.html`. The later named (5) archive has `transition.js`, `knowing.js`, `kin_physics.js`, `vectors.js`, `scenes.js` and tests; inspect it independently, not as an assumed replacement.
- Dual swarm: `materialized/dual_swarm/`, including `dynamic_swarm.mjs`, `swarm_live.mjs`, `formation.mjs`, `primitives.mjs`, `bantu.mjs`, and the embedded Codex3 / V64 / R65 source trees.
- Relational neural primitives: `materialized/synthia-neural-primitive-dec8/src/simulation/` contains actual relational learning, perception, relationship history, goal/action, and recursive composition modules/tests. Neural Network Builder and Primitive Neural Network Foundry originals are separate donors.
- Model Maker: `source/Modelmaker-repair/app.py` and its requirements are the original PyTorch/Transformers GPT-2 maker; inspect actual training entrypoint before wiring. This does not provide a pretrained individualized LLM.
- Tool Factory and ATO: exact copied entrypoint files under `source/generative/`. The complete dependency tree is in the pinned Generative Address upstream. Preserve ATO Foundry's collaboration with Tool Factory, Neural Net Maker, and Model Maker.
- State space: `materialized/SWARM-OS-source-locked-relational-state-space-pass-05/SWARM-OS-recursive-primitive-kernel/` and the V64 unified archive's `synthia/codex3/synthia-dual-swarm/core/` include actual state-space/relational code. The pinned Generative Address upstream is the current full semantic/strict-address implementation. Do not replace with hashes or round-robin addresses.
- Constitution: inspect the pinned Synthai2 ephemeris source; verify chart method, time zone, solar arc, and precise coordinate calculation, rather than treating a synthetic chart as the real person.

## Implementation direction

Keep the supplied paper authoritative with the single-LLM amendment. Preserve both swarm mechanisms and the four dimensional corners. Use one model appropriate to the environment; prefer an existing pretrained checkpoint with measured, separately attributable additions/learning rather than training random weights from scratch. Keep the Bantu morphology, paper-derived swarm rules, Semantic SpaceTime, Human Design and I Ching rule sets individually inspectable. Their empirical validity and contribution must be tested rather than presumed. No separate corner LLMs; no hash-derived substitutes for actual mechanics. Retain the lab as an experimental interface. Test each imported unit independently, then connect through actual adapters and record results and provenance. No claim of completed integration is made here.

## Baseline checks (Node v22.16.0, December 10)

- Uploaded continuity archive: 21 tests passed, 0 failed.
- Uploaded source-locked recursive state space: 38 tests passed, 0 failed.
- December 8 relational neural primitives: 10 tests passed, 0 failed.
- V64 Lean (5): organism 15/15; transition 21 checks passed; knowing, kin analytic and scenes selected checks passed. Exact original Lean baseline was located but this is not a full baseline test of all variants.
- Dual swarm: first run failed to resolve Acorn package metadata. In an isolated extraction only, supplied package.json exports for the existing `node_modules/acorn/dist/acorn.mjs` and `node_modules/acorn-walk/dist/walk.mjs`. Then dimensions 12/12, dynamic 8/8, formation 6/6, novelty 8/8 passed. Some scenarios still exhausted formation or returned null; passing tests do not establish full generative ability. Original archive unchanged.
- Bantu standalone archive: tests blocked by missing imports; use the complete dual-swarm source tree to resolve exact dependencies without invented algorithms.
- Model Maker, full Neural Network Builder, and end-to-end lab integration have not been executed here.

See manifest.json for exact sources and remaining gaps. The owner-supplied hexagram-mesh-automata.zip is inspected locally but not yet transferred. Full current Generative Address archive transfer hit connector limits; use the pinned upstream checkout instead.
