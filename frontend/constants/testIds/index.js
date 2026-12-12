
// Central registry of testID values used by automated tests.
//
// Structure: each feature lives in its own file (auth.js, cart.js, ...)
// and is re-exported from here, so consumers can use a single import.
//
// Adding a new feature:
//   1. Create constants/testIds/<feature>.js
//   2. Export named objects (e.g. `export const PROFILE = { ... }`)
//   3. Re-export here: `export * from './<feature>';`

export * from './auth';
