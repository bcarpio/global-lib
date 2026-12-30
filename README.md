# global-lib

A synthetic GLOBAL shared library for exercising OutcomeOps cross-workspace /
global symbol resolution (ADR-056). Lives in the Global Shared Libraries
(`is_global`) workspace. Exports `global_lib.crypto` (encrypt/decrypt) and
`global_lib.observability` (emit).

## About

This is a synthetic test fixture for [OutcomeOps](https://github.com/bcarpio/outcome-ops-ai-assist), used to test cross-repo symbol resolution. It pairs with [`eng-consumer`](https://github.com/bcarpio/eng-consumer). Licensed under the [Apache License 2.0](LICENSE).
