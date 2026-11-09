# global-lib

A synthetic GLOBAL shared library for exercising OutcomeOps cross-workspace /
global symbol resolution (ADR-056). Lives in the Global Shared Libraries
(`is_global`) workspace. Exports `global_lib.crypto` (encrypt/decrypt) and
`global_lib.observability` (emit).
