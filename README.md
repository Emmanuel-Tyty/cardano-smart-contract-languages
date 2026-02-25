# Cardano Smart Contract Languages: Complete Reference

Welcome to the comprehensive reference for all smart contract languages available in the Cardano ecosystem. This repository provides examples, documentation, and setup instructions for every major language that compiles to Untyped Plutus Core (UPLC) on Cardano.

## 🚀 Quick Start

Each language directory contains:
- **Example contracts** - Simple validator, minting policy, and reference scripts
- **Setup instructions** - Environment setup and toolchain installation
- **Documentation** - Language-specific guides and best practices

## 📋 Supported Languages

### Production-Ready Languages

| Language | Type | Status | Best For | Learning Curve |
|----------|------|--------|----------|----------------|
| **[Plinth](./plinth/)** | Haskell-based | ✅ Stable | Complex logic, formally verified contracts | High |
| **[Aiken](./aiken/)** | New language | ✅ Stable | Developer experience, efficiency | Medium |
| **[OpShin](./opshin/)** | Python subset | ✅ Stable | Python developers, rapid prototyping | Low |
| **[Helios](./helios/)** | TypeScript-like | ✅ Stable | Web developers, client-side integration | Medium |

### Advanced/Specialized Languages

| Language | Type | Status | Best For | Learning Curve |
|----------|------|--------|----------|----------------|
| **[Plutarch](./plutarch/)** | Haskell eDSL | ✅ Stable | Highly optimized contracts, minimal fees | Very High |
| **[Plu-ts](./plu-ts/)** | TypeScript eDSL | ✅ Beta | TypeScript integration, full-stack development | Medium |
| **[Scalus](./scalus/)** | Scala-based | 🚧 Alpha | JVM ecosystem, multiplatform development | High |
| **[Marlowe](./marlowe/)** | Financial DSL | ✅ Stable | Financial contracts, non-programmers | Low |

## 🎯 Language Selection Guide

### Choose **Plinth** (formerly Plutus Tx) if:
- You need formally verified smart contracts
- You're working on security-critical applications
- You want IOG's official support and tooling
- Your team has Haskell expertise

### Choose **Aiken** if:
- You want the best developer experience
- You need efficient contracts with lower fees
- You're building production dApps
- You prefer modern language features

### Choose **OpShin** if:
- You have a Python background
- You need rapid prototyping capabilities
- You want to leverage Python's data science ecosystem
- You prefer imperative programming patterns

### Choose **Helios** if:
- You're a JavaScript/TypeScript developer
- You need browser-based contract development
- You want unified client and contract development
- You're building web3 applications

### Choose **Plutarch** if:
- You need maximum optimization and minimal fees
- You're building high-frequency trading applications
- You have deep Haskell and UPLC knowledge
- Performance is more important than development speed

### Choose **Marlowe** if:
- You're building financial contracts
- You need visual contract development
- You want domain-specific guarantees
- You're not a programmer but understand finance

## 📚 Example Contracts

Each language directory contains implementations of:

1. **Simple Validator** - Basic UTXO validation with datum/redeemer
2. **Token Minting Policy** - NFT and fungible token creation
3. **Escrow Contract** - Multi-party escrow with dispute resolution
4. **Vesting Contract** - Time-locked token release
5. **Oracle Integration** - Price feed consumption

## 🛠️ Development Setup

### Prerequisites
- [Nix](https://nixos.org/download.html) (recommended for reproducible environments)
- [Docker](https://www.docker.com/) (alternative to Nix)
- [Cardano CLI](https://docs.cardano.org/development-guidelines/installing-the-cardano-node) for transaction building

### Quick Environment Setup

```bash
# Clone the repository
git clone [repository-url]
cd cardano-smart-contract-languages

# Choose your development method:

# Option 1: Using Nix (recommended)
nix develop

# Option 2: Using Docker
docker-compose up -d dev-environment

# Option 3: Language-specific setup
cd [language-directory]
# Follow the README.md in each directory
```

## 🧪 Testing

Each language example includes:
- Unit tests for contract logic
- Integration tests with mock transactions
- Property-based testing where applicable
- Gas/fee optimization benchmarks

Run all tests:
```bash
./scripts/test-all.sh
```

## 🔍 Comparison Table

| Feature | Plinth | Aiken | OpShin | Helios | Plutarch | Plu-ts | Scalus | Marlowe |
|---------|--------|--------|--------|--------|----------|---------|---------|---------|
| **Type Safety** | ★★★★★ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★★★★ | ★★★★☆ | ★★★★★ | ★★★★★ |
| **Developer Experience** | ★★☆☆☆ | ★★★★★ | ★★★★☆ | ★★★★☆ | ★★☆☆☆ | ★★★★☆ | ★★★☆☆ | ★★★★★ |
| **Performance** | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★★★★ | ★★★☆☆ | ★★★★☆ | ★★★★☆ |
| **Learning Curve** | ★☆☆☆☆ | ★★★☆☆ | ★★★★☆ | ★★★☆☆ | ★☆☆☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★★★★ |
| **Ecosystem Support** | ★★★★★ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | ★★★★☆ |
| **Documentation** | ★★★☆☆ | ★★★★★ | ★★★★☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | ★★☆☆☆ | ★★★★☆ |
| **Production Readiness** | ★★★★★ | ★★★★★ | ★★★★☆ | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★☆☆☆ | ★★★★★ |

## 📖 Learning Resources

### General Resources
- [Cardano Developer Portal](https://developers.cardano.org/)
- [Plutus Pioneer Program](https://github.com/input-output-hk/plutus-pioneer-program)
- [Essential Cardano](https://www.essentialcardano.io/)

### Language-Specific Resources
- **Plinth**: [Official IOG Documentation](https://plutus.readthedocs.io/)
- **Aiken**: [Official Aiken Guide](https://aiken-lang.org/)
- **OpShin**: [OpShin Documentation](https://opshin.opshin.dev/)
- **Helios**: [Helios Language Guide](https://www.hyperion-bt.org/helios-book/)
- **Plutarch**: [Plutarch Guide](https://github.com/Plutonomicon/plutarch-plutus)

## 🔄 Migration Guides

- [From Plutus Tx to Plinth](./docs/migration-plutus-to-plinth.md)
- [From Solidity to Aiken](./docs/migration-solidity-to-aiken.md)
- [From Python to OpShin](./docs/migration-python-to-opshin.md)
- [Language Interoperability](./docs/language-interoperability.md)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](./CONTRIBUTING.md) for:
- Adding new language examples
- Improving documentation
- Reporting issues or bugs
- Suggesting new features

### Current Status
- ✅ Language research and categorization
- ✅ Repository structure setup
- 🚧 Example contract implementations
- 🚧 Comprehensive documentation
- ⏳ Testing suite
- ⏳ CI/CD pipeline

## 📈 Ecosystem Statistics

| Language | Active Projects | GitHub Stars | Community Size | Latest Version |
|----------|----------------|--------------|----------------|----------------|
| Plinth | 50+ | 1.2k | Large | v1.35.0 |
| Aiken | 100+ | 900+ | Growing | v1.1.5 |
| OpShin | 20+ | 300+ | Medium | v0.23.0 |
| Helios | 15+ | 400+ | Small | v0.16.7 |
| Plutarch | 30+ | 600+ | Specialized | v1.10.0 |

## 🚨 Important Notes

1. **All languages compile to UPLC** - They all run on the same Cardano virtual machine
2. **Security considerations** - Only Plinth has formally verified compilation
3. **Gas costs** - Different languages may produce different execution costs
4. **Interoperability** - Contracts from different languages can interact
5. **Tooling maturity** - Varies significantly between languages

## 📞 Community & Support

- **Discord**: [Cardano Developers](https://discord.gg/cardano-developers)
- **Telegram**: Language-specific groups
- **Reddit**: [r/CardanoDevelopers](https://reddit.com/r/CardanoDevelopers)
- **Stack Overflow**: Use `cardano` and language-specific tags

## 📋 Working Group Session Agenda

This repository is designed for comprehensive coverage in working group sessions:

### Session Structure (3-4 hours recommended)
1. **Overview** (30 min) - Ecosystem landscape and UPLC compilation
2. **Production Languages** (90 min) - Plinth, Aiken, OpShin, Helios
3. **Advanced Languages** (60 min) - Plutarch, Plu-ts, Scalus, Marlowe
4. **Hands-on Examples** (45 min) - Contract walkthroughs
5. **Q&A and Decision Making** (30 min) - Choosing the right language

---

**Last Updated**: February 2026
**Maintainers**: Cardano Developer Community
**License**: MIT