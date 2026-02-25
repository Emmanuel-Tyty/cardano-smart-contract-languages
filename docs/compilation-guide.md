# Compiling Smart Contracts to Plutus (UPLC)

This guide covers how to compile smart contracts written in various Cardano languages to **Untyped Plutus Core (UPLC)**, the low-level execution format used by the Cardano blockchain.

## 🎯 Overview

All Cardano smart contract languages compile to the same target: **UPLC** (Untyped Plutus Core). This ensures:
- **Consistent execution** across all languages
- **Interoperability** between contracts written in different languages
- **Unified fee structure** and resource limits
- **Same security guarantees** from the Plutus Virtual Machine

## 📋 Compilation Quick Reference

| Language | Command | Output Format | File Extension |
|----------|---------|---------------|----------------|
| **Aiken** | `aiken build` | JSON + UPLC | `.json`, `.uplc` |
| **OpShin** | `opshin compile` | UPLC | `.uplc` |
| **Plinth** | `cabal run` | Plutus Script | `.plutus` |
| **Helios** | `Program.compile()` | JSON | `.json` |
| **Plutarch** | `pcompile` | Plutus Script | `.plutus` |
| **Plu-ts** | `compile()` | UPLC | `.uplc` |
| **Scalus** | `sbt compile` | UPLC | `.uplc` |
| **Marlowe** | `marlowe-cli` | Plutus Script | `.plutus` |

## 🦀 Aiken Compilation

Aiken provides the most developer-friendly compilation experience:

### Basic Compilation

```bash
# Initialize project (if needed)
aiken new my-project
cd my-project

# Check syntax and types
aiken check

# Compile all validators
aiken build

# Compile specific validator
aiken build --validator my_validator
```

### Output Files

```bash
# Aiken generates multiple output formats:
plutus.json       # Complete Plutus script with metadata
script.uplc       # Raw UPLC code
validator.addr    # Contract address
```

### Example Output Structure

```json
{
  "type": "PlutusScriptV2",
  "description": "My Validator",
  "cborHex": "590a4d590a4a0100003323323232...",
  "compiledCode": "590a4d590a4a0100003323323232...",
  "hash": "67f33146617a5e61936081db3b2117cbf59bd2123748f58ac9678656"
}
```

### Advanced Aiken Compilation

```bash
# Optimize for size
aiken build --optimize

# Generate documentation
aiken docs

# Export for specific environment
aiken build --target mainnet
aiken build --target testnet

# Custom output directory
aiken build --out-dir ./build
```

## 🐍 OpShin Compilation

OpShin compiles Python directly to UPLC:

### Basic Compilation

```bash
# Compile single contract
opshin compile contract.py

# This generates:
contract.uplc     # Raw UPLC code
contract.json     # Plutus script format
```

### Example Contract

```python
# contract.py
from opshin.prelude import *

def validator(datum: int, redeemer: int, context: ScriptContext) -> None:
    assert datum == redeemer, "Values must match"

# Compile
opshin compile contract.py
```

### Advanced OpShin Options

```bash
# Compile with optimizations
opshin compile --optimize contract.py

# Generate Plutus V1 (default is V2)
opshin compile --plutus-version 1 contract.py

# Compile to specific output
opshin compile contract.py -o my_contract.uplc

# Enable experimental features
opshin compile --experimental contract.py
```

## 🎓 Plinth (Plutus Tx) Compilation

Plinth uses Haskell's build system with Template Haskell:

### Project Setup

```haskell
-- src/MyValidator.hs
{-# LANGUAGE TemplateHaskell #-}
{-# LANGUAGE DataKinds #-}

module MyValidator where

import Plutus.Tx
import Plutus.Tx.Prelude
import Plutus.V2.Ledger.Api

{-# INLINABLE mkValidator #-}
mkValidator :: BuiltinData -> BuiltinData -> BuiltinData -> ()
mkValidator _ _ _ = ()

validator :: Validator  
validator = mkValidatorScript $$(compile [|| mkValidator ||])

-- Export compiled script
validatorScript :: Script
validatorScript = unValidatorScript validator
```

### Compilation Commands

```bash
# Build with Cabal
cabal build

# Run compilation script
cabal run export-script

# Generate Plutus files
cabal run -- --output scripts/
```

### Export Script Example

```haskell
-- export-script.hs
import Cardano.Api
import qualified Data.ByteString.Short as SBS
import qualified Data.ByteString.Lazy as LBS

main :: IO ()
main = do
  let script = validatorScript
  let scriptSBS = SBS.toShort $ LBS.toStrict $ serialise script
  
  -- Write to file
  writeFile "validator.plutus" (show $ PlutusScript scriptSBS)
  putStrLn "Script exported to validator.plutus"
```

## 🌐 Helios Compilation

Helios can compile in both browser and Node.js environments:

### Browser Compilation

```html
<script src="https://unpkg.com/@hyperionbt/helios@latest/helios.js"></script>
<script>
// Define contract
const src = `
spending example

func main(datum: Int, redeemer: Int, ctx: ScriptContext) -> Bool {
    datum == redeemer
}
`;

// Compile
const program = helios.Program.new(src);
const compiled = program.compile();

// Get UPLC
const uplc = compiled.serialize();
console.log("UPLC:", uplc);
</script>
```

### Node.js Compilation

```javascript
// compile.js
const helios = require('@hyperionbt/helios');
const fs = require('fs');

// Load contract source
const src = fs.readFileSync('contract.hl', 'utf8');

// Compile
const program = helios.Program.new(src);
const compiled = program.compile();

// Export formats
const plutusJson = {
    type: "PlutusScriptV2",
    description: "Helios Contract",
    cborHex: compiled.serialize()
};

// Write output files
fs.writeFileSync('contract.json', JSON.stringify(plutusJson, null, 2));
fs.writeFileSync('contract.uplc', compiled.serialize());

console.log("Compilation complete!");
```

```bash
# Run compilation
node compile.js
```

## ⚡ Plutarch Compilation

Plutarch provides low-level control over UPLC generation:

### Basic Setup

```haskell
{-# LANGUAGE OverloadedStrings #-}

import Plutarch
import Plutarch.Api.V2
import Plutarch.Prelude

-- Define validator
myValidator :: Term s (PData :--> PData :--> PScriptContext :--> PUnit)  
myValidator = plam $ \datum redeemer ctx ->
  pif (datum #== redeemer)
    (pconstant ())
    perror

-- Compile
compiled :: Script
compiled = compile myValidator
```

### Export Script

```haskell
-- export.hs
import Plutarch.Script (serialiseScript)
import qualified Data.ByteString.Base16 as Base16

main :: IO ()
main = do
  let script = compile myValidator
  let serialised = serialiseScript script
  let hex = Base16.encode serialised
  
  writeFile "plutarch_validator.plutus" (show hex)
  putStrLn "Plutarch script exported"
```

```bash
# Compile and export
cabal run export-plutarch
```

## 📦 Plu-ts Compilation

Plu-ts compiles TypeScript to UPLC:

### Setup and Compilation

```typescript
// contract.ts
import { 
    compile, 
    Address, 
    PScriptContext, 
    PData,
    pBool,
    pfn
} from "@harmoniclabs/plu-ts";

// Define validator
const myValidator = pfn([
    PData.type,  // datum
    PData.type,  // redeemer  
    PScriptContext.type
], pBool)
((datum, redeemer, ctx) => {
    // Validation logic here
    return pBool(true);
});

// Compile
const compiled = compile(myValidator);

// Export
console.log("UPLC:", compiled.serialize());
```

```bash
# Compile TypeScript and run
npx tsc contract.ts
node contract.js
```

## ⚖️ Scalus Compilation

Scalus uses sbt for compilation:

### Project Structure

```scala
// src/main/scala/MyValidator.scala
import scalus.uplc.Program
import scalus.builtin.Data

class MyValidator extends ValidatorCompanion {
  def validator(datum: Data, redeemer: Data, ctx: Data): Boolean = {
    // Validation logic
    true
  }
}

// Companion object for compilation
object MyValidator extends MyValidator
```

### Build Configuration

```scala
// build.sbt
ThisBuild / scalaVersion := "3.3.0"

libraryDependencies ++= Seq(
  "org.scalus" %% "scalus" % "0.2.0"
)
```

### Compilation Commands

```bash
# Compile to UPLC
sbt compile

# Generate script files
sbt "runMain MyValidator"

# Export scripts
sbt "runMain scalus.scripts.Export"
```

## 💼 Marlowe Compilation

Marlowe has specialized compilation for financial contracts:

### Using Marlowe CLI

```bash
# Install Marlowe CLI
curl -L https://github.com/input-output-hk/marlowe-cardano/releases/latest/download/marlowe-cli-linux -o marlowe-cli

# Create contract from template
marlowe-cli template simple --minimum-ada 2000000 --party Alice --party Bob --deposit-deadline 1234567890 --withdrawal-deadline 1234567890 > contract.json

# Compile to Plutus
marlowe-cli contract plutus --contract-file contract.json --out-file contract.plutus

# Validate contract
marlowe-cli contract validate --contract-file contract.json
```

### Marlowe DSL Compilation

```haskell
-- contract.hs
import Language.Marlowe

simpleContract :: Contract
simpleContract = 
  When [Case (Deposit "Alice" "Alice" ada (Constant 100))
             (Pay "Alice" (Party "Bob") ada (Constant 100) Close)]
       (Slot 100) Close

-- Export to JSON and Plutus
main :: IO ()
main = do
  writeFile "contract.json" (show simpleContract)
  -- Compile with marlowe-cli
```

## 🔍 Understanding UPLC Output

All languages produce similar UPLC output:

### UPLC Structure

```
(program
  1.0.0
  (con integer 1)
)
```

### Common UPLC Patterns

```haskell
-- Function application
[ (lam x (var x)) (con integer 42) ]

-- Builtin functions  
[ (builtin addInteger) (con integer 1) (con integer 2) ]

-- Control flow
[ (force (case (con integer 0) [(con integer 1)] (con integer 2))) ]
```

## 📊 Compilation Comparison

### Performance Characteristics

| Language | Compilation Speed | Output Size | Optimization Level |
|----------|------------------|-------------|-------------------|
| **Aiken** | Fast | Small | High |
| **OpShin** | Medium | Medium | Medium |
| **Plinth** | Slow | Medium | High |
| **Helios** | Fast | Medium | Medium |
| **Plutarch** | Slow | Very Small | Very High |
| **Plu-ts** | Medium | Medium | Medium |
| **Scalus** | Medium | Small | High |
| **Marlowe** | Fast | Small | High (Domain-specific) |

### Output Format Compatibility

```bash
# All languages can output to these formats:
contract.uplc         # Raw UPLC text
contract.json         # Plutus script JSON (most common)
contract.plutus       # Legacy Plutus format
contract.cbor         # CBOR binary encoding
```

## 🧪 Testing Compiled Contracts

### Using Cardano CLI

```bash
# Calculate script hash
cardano-cli transaction policyid --script-file contract.plutus

# Build transaction with script
cardano-cli transaction build \
  --tx-in $UTXO \
  --tx-in-script-file contract.plutus \
  --tx-in-datum-file datum.json \
  --tx-in-redeemer-file redeemer.json \
  --change-address $ADDRESS \
  --out-file tx.raw
```

### Script Size Analysis

```bash
# Check script size (important for fees)
ls -la *.plutus
wc -c contract.uplc

# Optimize for size if too large
# Each language has different optimization flags
```

## 🚀 Deployment Pipeline

### Typical Workflow

```bash
# 1. Develop and test locally
aiken test                    # or language-specific tests

# 2. Compile for target network
aiken build --target mainnet

# 3. Verify compilation
cardano-cli transaction policyid --script-file contract.plutus

# 4. Test on testnet
# ... deploy to testnet first

# 5. Deploy to mainnet
# ... final deployment
```

### CI/CD Integration

```yaml
# .github/workflows/compile.yml
name: Compile Contracts
on: [push, pull_request]

jobs:
  compile:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      # Aiken compilation
      - name: Install Aiken
        run: curl -sSfL https://install.aiken-lang.org | bash
        
      - name: Compile Aiken contracts
        run: |
          cd aiken/
          aiken build
          
      # OpShin compilation
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
          
      - name: Compile OpShin contracts
        run: |
          pip install opshin
          cd opshin/
          opshin compile contracts/*.py
          
      # Upload artifacts
      - name: Upload compiled scripts
        uses: actions/upload-artifact@v3
        with:
          name: compiled-contracts
          path: |
            **/*.plutus
            **/*.uplc
            **/*.json
```

## 🔧 Troubleshooting Compilation

### Common Issues

1. **"Free variable" errors**
   ```bash
   # Solution: Ensure all functions are properly inlined
   {-# INLINABLE myFunction #-}  # Haskell
   # or use proper imports in other languages
   ```

2. **Script too large**
   ```bash
   # Solutions:
   - Use optimization flags
   - Split complex logic
   - Remove unnecessary imports
   - Use more efficient algorithms
   ```

3. **Type errors during compilation**
   ```bash
   # Check language-specific type requirements
   # Ensure proper PlutusData derivations
   # Verify datum/redeemer types match
   ```

### Debug Compilation

```bash
# Enable verbose output for most compilers
aiken build --verbose
opshin compile --debug contract.py
cabal build --verbose

# Inspect intermediate representations
# Most languages provide ways to see IR before UPLC
```

## 📚 Additional Resources

- **Aiken Compilation**: [aiken-lang.org/language-guide/modules](https://aiken-lang.org/language-guide/modules)
- **OpShin Compilation**: [opshin.opshin.dev/docs/compilation](https://opshin.opshin.dev/docs/)
- **Plutus Compilation**: [plutus.readthedocs.io/en/latest/explanations/plutus-tx.html](https://plutus.readthedocs.io/en/latest/)
- **UPLC Specification**: [plutus.readthedocs.io/en/latest/reference/plutus-core-spec.html](https://plutus.readthedocs.io/en/latest/)

---

**Next Steps**: Choose your language, compile your first contract, and test it on Cardano testnet!