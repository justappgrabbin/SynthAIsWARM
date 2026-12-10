# Existing Synthia donor integration

Target: preserve the existing Synthia Experimental Lab UI and the supplied architecture paper; replace approximations with existing implementations. This branch does not claim the lab is repaired.

## Retrieve sources

Run `git submodule update --init --recursive` from the project root, or run `node integration/fetch-donors.mjs` if the environment imports the branch without submodules. The manifest pins immutable commits; do not replace the donor source with newly invented logic. These are full upstream references; large repositories may require significant storage. No dependency installation or training is automatically launched.

## Implementation map

### Generative-address-system
Pinned: `ce1704d5d53d5729b499463f7eeaf5dcd5091550` ([source](https://github.com/justappgrabbin/Generative-address-system/tree/ce1704d5d53d5729b499463f7eeaf5dcd5091550))

Canonical addressing, execution spine, native automata and swarm bridge; original Neural Network Builder ZIP. The neural.build and foundry.build capabilities need real callable adapters; image ModelMaker is not the language-model trainer.

- `donors/generative-address/Synthia-Generative-Address-Morphology-Integrated-v0.2.1-RUNNABLE/authorities/execution-spine/src/canonical-address.mjs`
- `donors/generative-address/Synthia-Generative-Address-Morphology-Integrated-v0.2.1-RUNNABLE/src/swarm-morph-runtime.mjs`
- `donors/generative-address/Synthia-Generative-Address-Morphology-Integrated-v0.2.1-RUNNABLE/extensions/generative-address-morphology/src/core/strict-address.mjs`
- `donors/generative-address/Synthia-Generative-Address-Morphology-Integrated-v0.2.1-RUNNABLE/extensions/generative-address-morphology/vendor/Neural-Network-Builder.zip`
- `donors/generative-address/Synthia-Generative-Address-Morphology-Integrated-v0.2.1-RUNNABLE/extensions/klein-neural-symbolic/README.md`
- `donors/generative-address/Synthia-Generative-Address-Morphology-Integrated-v0.2.1-RUNNABLE/docs/SWARM-STATE-SPACE-INTEGRATION.md`
- `donors/generative-address/Synthia-Generative-Address-Morphology-Integrated-v0.2.1-RUNNABLE/package.json`

### language-contact-model
Pinned: `c719c17bfe6eac70ba191aac7ad63d89dbb6bc7a` ([source](https://github.com/justappgrabbin/language-contact-model/tree/c719c17bfe6eac70ba191aac7ad63d89dbb6bc7a))

Existing integrated Tool Factory and ATO Boolean engine; Klein contact language network, tool supervision, ordered context. Diagnostic checkpoint only, not proven conversational LLM.

- `donors/language-contact/README.md`
- `donors/language-contact/vendor/synthai-generative/vendor/ato-core/src/boolean-ato.mjs`
- `donors/language-contact/vendor/synthai-generative/vendor/integrated-tool-factory/src/integrated-tool-factory.mjs`
- `donors/language-contact/vendor/synthai-generative/vendor/integrated-tool-factory/src/ato-native-bridge.mjs`
- `donors/language-contact/neural/klein_lm.py`
- `donors/language-contact/neural/train.py`
- `donors/language-contact/neural/tool_training.py`

### Stellarproximology-lab
Pinned: `dd31be007da9829df74460a82331aecf8634a1df` ([source](https://github.com/justappgrabbin/Stellarproximology-lab/tree/dd31be007da9829df74460a82331aecf8634a1df))

Real causal GPT-2 tokenizer/model construction, training and safetensors export. Not already wired to individual constitution; Python/PyTorch adapter and training resources required.

- `donors/model-maker/Modelmaker-repair/app.py`

### Autoassembler
Pinned: `cf89eb6f7697efcc9c4bdcd419bd6fbaaa738aa9` ([source](https://github.com/justappgrabbin/Autoassembler/tree/cf89eb6f7697efcc9c4bdcd419bd6fbaaa738aa9))

Recent generative-address/federated mesh implementation with vendored canonical authority. Use the existing adapter where compatible; not a second address authority.

- `donors/auto-assembler/server/generativeAuthorities/PROVENANCE.json`
- `donors/auto-assembler/server/generativeAuthorities/index.ts`
- `donors/auto-assembler/server/generativeSystemsEngine.ts`
- `donors/auto-assembler/server/generativeSystems.test.mjs`

### klein-agent
Pinned: `78ea0e28c70d7a5d4c288279025a493ceccbde5d` ([source](https://github.com/justappgrabbin/klein-agent/tree/78ea0e28c70d7a5d4c288279025a493ceccbde5d))

Existing Klein runtime/skill integration and astronomical chart donor. Confirm exact chart systems and time handling before using; not proof of a complete Human Design calculation.

- `donors/klein-agent/README.md`
- `donors/klein-agent/skills/astrology/README.md`
- `donors/klein-agent/skills/astrology/docs/birth_to_chart_design.md`
- `donors/klein-agent/klein_tools_fixed/klein_autoling.py`
- `donors/klein-agent/klein_tools_fixed/klein_diseminer.py`

## Integration work

1. Address engine: use the original 13-field address authority and strict validator; verify the actual birth-chart engine separately. Never infer planetary/dimensional positions via hashes, latitude shortcuts or round-robin assignment.
2. Swarm: mount the existing automata and mesh, route real execution through them, and connect live traces to the existing workbench. Keep the four dimensional functions and emergent Space. Use the native-only condition as a control. The donor swarm bridge is not proof of complete generative swarm intelligence.
3. ATO Foundry and Tool Factory: connect the existing Boolean/ATO operators and integrated Tool Factory; use real produced executable constituents and preserve provenance. Verify the original Foundry callback rather than passing a synthetic implementation as genuine. The existing Autoassembler has related adapters and tests.
4. Neural Net Maker: inspect the original Neural-Network-Builder archive before adapting its API. Its role is relationship formation and learning across the swarm, not merely supplying seeded weight arrays to a language model. Keep its distinct function. Do not declare a relationship learned without actual evidence.
5. Model Maker: use real causal model construction/training/export, connected to ATO Foundry, Tool Factory and Neural Net Maker; produce one individualized language model, scaled to available resources. Train on consented, appropriately represented inputs; the original model trainer does not establish a scientific relationship between design-derived data and personality. Preserve the native JavaScript baseline independently. Python training can be an isolated experimental adapter if the host supports it, not a mandatory replacement of the browser runtime. Use actual inference, not six ranked words in a fixed response template. No four separate LLMs.
6. Keep the existing lab and verification UI; connect to actual donor methods and retain useful existing work. Run upstream tests before integration and end-to-end tests after. Compare native-only, model-only, integrated and relevant ablations; demonstrate actual novel task execution, learned relations, artifact persistence/reload and inference. Report measured results and failures separately. Do not claim successful model training or architectural fidelity from a hash, compilation, visualization or self-asserted status.

## Explicit unresolved items

- Actual callable Neural Network Builder interface and relational training integration
- Complete original Bantu relational morphology implementation and exact standalone Foundry entrypoint not yet verified
- Chart engine exact Fagan-Allen/Draconic conventions, 88 degree design calculation and dimensional assignment must be validated; do not use invented defaults
- Full model personalization, persistence, reload and task-quality evaluation not demonstrated

Do not alter the original donor repositories. Do not publish secrets, birth data or private user instructions. This handoff contains project integration requirements only.
