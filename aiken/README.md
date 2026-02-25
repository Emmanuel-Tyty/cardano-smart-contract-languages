# Aiken Smart Contracts

Aiken is a modern, functional programming language specifically designed for writing smart contracts on Cardano. It offers excellent developer experience with clear error messages, built-in testing, and efficient UPLC compilation.

## 🚀 Quick Start

### Prerequisites
- [Aiken](https://aiken-lang.org/installation-instructions) v1.1.5 or later
- [Deno](https://deno.land/manual/getting_started/installation) (for off-chain code)

### Installation

```bash
# Install Aiken
curl -sSfL https://install.aiken-lang.org | bash

# Verify installation
aiken --version
```

### Project Setup

```bash
# Create new Aiken project
aiken new my-project
cd my-project

# Check project structure
aiken check

# Build project
aiken build

# Run tests
aiken test
```

## 📁 Project Structure

```
aiken/
├── README.md
├── aiken.toml              # Project configuration
├── lib/                    # External dependencies
├── validators/             # Smart contract validators
│   ├── vesting.ak         # Time-locked vesting contract
│   ├── escrow.ak          # Multi-party escrow
│   └── nft_mint.ak        # NFT minting policy
├── tests/                  # Test files
│   ├── vesting_test.ak    # Vesting contract tests
│   └── escrow_test.ak     # Escrow contract tests
└── examples/              # Usage examples
    └── vesting_example.ts  # Deno/TypeScript example
```

## 📝 Example Contracts

### 1. Vesting Contract

A time-locked vesting contract that releases tokens over time.

**Features:**
- Linear vesting over a specified period
- Beneficiary can claim unlocked tokens
- Creator can cancel before vesting starts
- Supports partial withdrawals

**Use Cases:**
- Employee token vesting
- Investor lockup periods
- Gradual token releases

### 2. Escrow Contract  

A multi-party escrow with dispute resolution.

**Features:**
- Buyer deposits funds
- Seller can claim after delivery
- Arbitrator can resolve disputes
- Automatic refunds after timeout

**Use Cases:**
- Marketplace transactions
- Service agreements
- Freelance payments

### 3. NFT Minting Policy

A simple NFT minting policy with access control.

**Features:**
- Single mint per token name
- Owner-controlled minting
- Metadata validation
- Burn prevention

**Use Cases:**
- Art NFTs
- Certificates
- Digital collectibles

## 🧪 Testing

Aiken provides built-in testing capabilities:

```bash
# Run all tests
aiken test

# Run specific test
aiken test vesting_test

# Verbose output
aiken test --verbose
```

### Test Example

```aiken
use aiken/testing

test vesting_unlock_after_time() {
  let datum = VestingDatum {
    beneficiary: #"beneficiary_pkh",
    amount: 1000000,
    start_time: 1000,
    duration: 100
  }
  
  let redeemer = Unlock { current_time: 1050 }
  
  let unlocked = calculate_unlocked(datum, redeemer.current_time)
  unlocked == 500000 // 50% after half duration
}
```

## 🔧 Development Tools

### Language Server Protocol (LSP)

Aiken provides LSP support for editors:

```bash
# For VS Code
# Install the Aiken extension from the marketplace

# For Neovim/Vim
# Configure your LSP client to use 'aiken lsp'
```

### Formatter

```bash
# Format all files
aiken fmt

# Check formatting
aiken fmt --check
```

### Documentation

```bash
# Generate documentation
aiken docs

# Serve docs locally
aiken docs --serve
```

## 📊 Performance Characteristics

Aiken generates highly optimized UPLC code:

| Contract Type | CPU Units | Memory Units | Script Size |
|---------------|-----------|--------------|-------------|
| Simple Validator | ~500K | ~1.5K | ~800 bytes |
| Vesting Contract | ~800K | ~2K | ~1.2KB |
| NFT Minting | ~400K | ~1K | ~600 bytes |

## 🏗️ Architecture

### Validator Structure

```aiken
validator my_validator(
  datum: MyDatum,
  redeemer: MyRedeemer,
  context: ScriptContext,
) -> Bool {
  // Validation logic
  True
}
```

### Data Types

```aiken
type MyDatum {
  owner: ByteArray,
  value: Int,
  deadline: Int,
}

type MyRedeemer {
  action: Action,
  signature: ByteArray,
}

type Action {
  Deposit
  Withdraw
  Cancel
}
```

## 🔗 Off-Chain Integration

### With Lucid (TypeScript)

```typescript
import { Lucid, Blockfrost, fromText } from "lucid-cardano";

const lucid = await Lucid.new(
  new Blockfrost("https://cardano-mainnet.blockfrost.io/api/v0", "your-api-key"),
  "Mainnet"
);

// Load compiled validator
const validator = JSON.parse(await Deno.readTextFile("./plutus.json"));

// Build transaction
const tx = await lucid
  .newTx()
  .payToContract(validatorAddress, { inline: datum }, { lovelace: 2000000n })
  .complete();

const signedTx = await tx.sign().complete();
const txHash = await signedTx.submit();
```

### With CardanoSharp (C#)

```csharp
using CardanoSharp.Wallet.Extensions;
using CardanoSharp.Wallet.Models.Transactions;

// Load validator script
var plutusScript = PlutusScriptBuilder.Create
    .SetScript(File.ReadAllBytes("validator.uplc"))
    .Build();

// Build transaction
var transactionBuilder = TransactionBuilder.Create;
// ... transaction building logic
```

## 📚 Advanced Features

### Property-Based Testing

```aiken
use aiken/testing/fuzz

test fuzz_vesting_calculation(amount via int(), progress via int()) {
  when amount > 0 && progress >= 0 && progress <= 100 {
    let unlocked = calculate_unlocked_percentage(amount, progress)
    unlocked >= 0 && unlocked <= amount
  } else {
    True // Skip invalid inputs
  }
}
```

### Custom Error Messages

```aiken
validator my_validator(...) -> Bool {
  expect Some(output) = find_script_output(outputs)
  
  expect output.value >= minimum_output
    |> error(@"Output value too low")
  
  expect check_signature(redeemer.signature, datum.owner)
    |> error(@"Invalid signature")
  
  True
}
```

### Optimization Tips

1. **Use built-in functions** - More efficient than custom implementations
2. **Minimize script size** - Smaller scripts cost less
3. **Early termination** - Return False/True as soon as possible
4. **Efficient data structures** - Use appropriate types for your data

## 🎯 Best Practices

### Code Organization
- Keep validators focused and single-purpose
- Use type aliases for complex types
- Extract common logic into utility functions
- Write comprehensive tests

### Security Guidelines
- Always validate input data
- Check all required signatures
- Verify time constraints carefully
- Handle edge cases explicitly

### Gas Optimization
- Use `when` instead of multiple `if` statements
- Minimize memory allocations
- Prefer built-in functions
- Test with realistic data sizes

## 🔍 Debugging

### Common Issues

1. **Type Errors**
   ```
   Error: Type mismatch
   Expected: Int
   Found: String
   ```
   Solution: Check data types in your function calls

2. **Validation Failures**
   ```
   Transaction failed: ValidationError
   ```
   Solution: Add trace statements to debug validation logic

### Debug Techniques

```aiken
use aiken/io

validator debug_validator(...) -> Bool {
  io.println(@"Checking datum: ")
  io.println(datum)
  
  let condition1 = check_time(datum.deadline)
  io.println(@"Time check: ")
  io.println(condition1)
  
  condition1 && check_signature(...)
}
```

## 📈 Migration from Other Languages

### From Plutus Tx (Haskell)

| Plutus Tx | Aiken | Notes |
|-----------|-------|-------|
| `PubKeyHash` | `ByteArray` | 28-byte identifier |
| `POSIXTime` | `Int` | Milliseconds since epoch |
| `Value` | `Value<a>` | Generic over currency |
| `Validator` | `validator` | Function definition |

### From Solidity

| Solidity | Aiken | Notes |
|----------|-------|-------|
| `address` | `ByteArray` | Public key hash |
| `uint256` | `Int` | Arbitrary precision |
| `mapping` | `AssocList` | Key-value pairs |
| `require()` | `expect` | Assertion with error |

## 🌟 Showcase Projects

### Production dApps using Aiken:
- **Encoins**: Privacy-focused protocol
- **Book.io**: Decentralized publishing
- **NEWM.io**: Music industry platform
- **Fortuna**: Proof-of-work protocol

### Community Projects:
- DEXs and AMMs
- NFT marketplaces
- Gaming protocols
- DeFi lending platforms

## 🤝 Community Resources

- **Website**: [aiken-lang.org](https://aiken-lang.org/)
- **Discord**: [Aiken Community](https://discord.gg/aiken)
- **GitHub**: [aiken-lang/aiken](https://github.com/aiken-lang/aiken)
- **Documentation**: [aiken-lang.org/language-guide](https://aiken-lang.org/language-guide)

---

**Next Steps**: Explore the example contracts in this directory and try building your own validators!