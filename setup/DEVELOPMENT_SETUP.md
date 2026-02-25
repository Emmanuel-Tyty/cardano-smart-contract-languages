# Cardano Smart Contract Development Environment Setup

This guide provides comprehensive setup instructions for all smart contract languages in the Cardano ecosystem. Choose your preferred development approach and language combination.

## 🎯 Quick Setup Matrix

| Language | Complexity | Time | Best For |
|----------|------------|------|----------|
| **Aiken** | ⭐⭐ | 15 min | New developers, modern workflow |
| **OpShin** | ⭐ | 10 min | Python developers |
| **Helios** | ⭐⭐ | 15 min | JavaScript/TypeScript developers |
| **Plinth** | ⭐⭐⭐⭐ | 45 min | Security-critical applications |
| **Plutarch** | ⭐⭐⭐⭐⭐ | 60 min | Advanced optimization |
| **Marlowe** | ⭐ | 20 min | Financial contracts |
| **Plu-ts** | ⭐⭐⭐ | 30 min | Full-stack TypeScript |
| **Scalus** | ⭐⭐⭐⭐ | 45 min | JVM ecosystem |

## 🛠️ Prerequisites

### Universal Requirements

All Cardano smart contract development requires:

```bash
# Git for version control
git --version

# Node.js for tooling (v16+)
node --version
npm --version

# Optional but recommended: Docker
docker --version
```

### Platform-Specific Setup

#### macOS

```bash
# Install Xcode command line tools
xcode-select --install

# Install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install common dependencies
brew install git nodejs curl
```

#### Ubuntu/Debian

```bash
# Update package list
sudo apt update

# Install common dependencies
sudo apt install -y git nodejs npm curl build-essential pkg-config libssl-dev

# Install additional development tools
sudo apt install -y jq unzip
```

#### Windows

```powershell
# Install Chocolatey (package manager)
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Install common tools
choco install git nodejs python3 vscode

# Or use Windows Subsystem for Linux (WSL) - recommended
wsl --install -d Ubuntu
```

## 🌟 Recommended: Nix Development Environment

Nix provides reproducible, isolated development environments for all languages:

### Install Nix

```bash
# Install Nix with flakes support
curl --proto '=https' --tlsv1.2 -sSf -L https://install.determinate.systems/nix | sh -s -- install

# Enable experimental features
echo "experimental-features = nix-command flakes" | sudo tee -a /etc/nix/nix.conf

# Restart shell or source profile
source ~/.nix-profile/etc/profile.d/nix.sh
```

### Use Project Flake

```bash
# Clone this repository
git clone <repository-url>
cd cardano-smart-contract-languages

# Enter development environment with all languages
nix develop

# Or language-specific environments
nix develop .#aiken-env
nix develop .#opshin-env
nix develop .#plinth-env
```

## 📋 Language-Specific Setup

### 🦀 Aiken Setup

Aiken is the easiest to get started with:

```bash
# Install Aiken (Linux/macOS)
curl -sSfL https://install.aiken-lang.org | bash

# Add to PATH
echo 'export PATH="$HOME/.aiken/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

# Verify installation
aiken --version

# Install VS Code extension (optional)
code --install-extension aiken-lang.aiken

# Create test project
aiken new hello-world
cd hello-world
aiken check
aiken build
aiken test
```

**Windows Installation:**
```powershell
# Download latest release from GitHub
Invoke-WebRequest -Uri "https://github.com/aiken-lang/aiken/releases/latest/download/aiken-x86_64-pc-windows-msvc.zip" -OutFile "aiken.zip"

# Extract and add to PATH
Expand-Archive -Path "aiken.zip" -DestinationPath "$env:USERPROFILE\.aiken"
$env:PATH += ";$env:USERPROFILE\.aiken"
```

### 🐍 OpShin Setup

OpShin leverages Python's ecosystem:

```bash
# Ensure Python 3.8+ is installed
python3 --version
pip3 --version

# Install OpShin
pip3 install opshin

# Install additional development tools
pip3 install pycardano pytest hypothesis mypy black isort

# Verify installation
opshin --version

# Create test project
mkdir my-opshin-project
cd my-opshin-project
mkdir -p contracts tests

# Create a simple contract
cat > contracts/hello.py << 'EOF'
from opshin.prelude import *

def validator(datum: int, redeemer: int, context: ScriptContext) -> None:
    assert datum == redeemer, "Datum must equal redeemer"
EOF

# Compile contract
opshin compile contracts/hello.py
```

**Virtual Environment (Recommended):**
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install OpShin in virtual environment
pip install opshin pycardano

# Deactivate when done
deactivate
```

### 🌐 Helios Setup

Helios runs in browsers and Node.js:

```bash
# No installation required! Helios is a single JavaScript file

# For Node.js development
npm init -y
npm install @hyperionbt/helios

# Create test project
mkdir helios-project
cd helios-project

# Download Helios compiler (optional, for offline use)
curl -L -o helios.js https://github.com/Hyperion-BT/Helios/releases/latest/download/helios.js

# Create test contract
cat > vesting.hl << 'EOF'
spending vesting

struct Datum {
    beneficiary: PubKeyHash
    amount: Int
}

func main(datum: Datum, _, ctx: ScriptContext) -> Bool {
    ctx.tx.is_signed_by(datum.beneficiary)
}
EOF
```

**Browser Setup:**
```html
<!DOCTYPE html>
<html>
<head>
    <title>Helios Contract</title>
    <script src="https://unpkg.com/@hyperionbt/helios@latest/helios.js"></script>
</head>
<body>
    <script>
        // Use Helios directly in browser
        const program = helios.Program.new(`
            spending example
            func main(_, _, _) -> Bool { true }
        `);
        console.log("Contract compiled:", program.compile());
    </script>
</body>
</html>
```

### 🎓 Plinth Setup (Advanced)

Plinth requires Haskell development environment:

```bash
# Install GHC and Cabal
curl --proto '=https' --tlsv1.2 -sSf https://get-ghcup.haskell.org | sh
source ~/.ghcup/env

# Install specific versions
ghcup install ghc 9.2.8
ghcup install cabal 3.10.1.0
ghcup set ghc 9.2.8

# Install Plutus dependencies (this takes 30+ minutes)
git clone https://github.com/input-output-hk/plutus-apps.git
cd plutus-apps
git checkout main

# Using Nix (recommended for Plinth)
nix develop
cabal update
cabal build all

# Test installation
cd plutus-example
cabal run
```

**Alternative: IOG Dev Container**
```bash
# Clone IOG's development environment
git clone https://github.com/input-output-hk/plutus-starter.git
cd plutus-starter

# Use with VS Code Dev Containers extension
code .
# VS Code will prompt to reopen in container
```

**Cabal Project Configuration:**
```cabal
-- cabal.project
packages: .

-- Plutus revision (update as needed)
source-repository-package
  type: git
  location: https://github.com/input-output-hk/plutus.git
  tag: <commit-hash>
  subdir: plutus-tx
          plutus-tx-plugin
          plutus-ledger-api
          plutus-core

allow-newer: *
optimize: False
```

### ⚡ Plutarch Setup (Expert)

Plutarch requires advanced Haskell knowledge:

```bash
# Ensure Plinth environment is set up first
# (follow Plinth setup above)

# Clone Plutarch
git clone https://github.com/Plutonomicon/plutarch-plutus.git
cd plutarch-plutus

# Build with Nix (recommended)
nix develop
cabal build

# Or use provided shell
nix-shell

# Test Plutarch
cabal run plutarch-test
```

**Stack Configuration (Alternative):**
```yaml
# stack.yaml
resolver: lts-19.33

extra-deps:
  - git: https://github.com/input-output-hk/plutus.git
    commit: <commit-hash>
    subdirs:
      - plutus-core
      - plutus-tx
      - plutus-ledger-api

  - git: https://github.com/Plutonomicon/plutarch-plutus.git
    commit: main

ghc-options:
  "$everything": -haddock
```

### 💼 Marlowe Setup

Marlowe provides visual and code interfaces:

```bash
# Install Marlowe CLI
curl -L https://github.com/input-output-hk/marlowe-cardano/releases/latest/download/marlowe-cli-linux -o marlowe-cli
chmod +x marlowe-cli
sudo mv marlowe-cli /usr/local/bin/

# Verify installation
marlowe-cli --version

# Install Marlowe Runtime (optional, for full environment)
git clone https://github.com/input-output-hk/marlowe-cardano.git
cd marlowe-cardano
nix develop
```

**Marlowe Playground (Browser):**
Visit: https://play.marlowe.iohk.io

**VS Code Integration:**
```bash
# Install Marlowe extension
code --install-extension marlowe.marlowe-language-server
```

### 📦 Plu-ts Setup

Plu-ts is TypeScript-based:

```bash
# Ensure Node.js 16+ is installed
node --version

# Create new project
mkdir pluts-project
cd pluts-project
npm init -y

# Install plu-ts
npm install @harmoniclabs/pluts
npm install --save-dev typescript @types/node

# Create TypeScript config
cat > tsconfig.json << 'EOF'
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  }
}
EOF

# Test installation
cat > test.ts << 'EOF'
import { Address, Credential, Script } from "@harmoniclabs/pluts";
console.log("Plu-ts installed successfully!");
EOF

npx tsc test.ts && node test.js
```

### ⚖️ Scalus Setup (Experimental)

Scalus requires Scala 3 environment:

```bash
# Install Scala and sbt
curl -fL https://github.com/coursier/launchers/raw/master/cs-x86_64-pc-linux.gz | gzip -d > cs
chmod +x cs
sudo mv cs /usr/local/bin/

# Install Scala toolchain
cs setup
source ~/.profile

# Clone Scalus
git clone https://github.com/nau/scalus.git
cd scalus

# Build with sbt
sbt compile test

# Or use provided Nix environment
nix develop
```

**SBT Project Setup:**
```scala
// build.sbt
ThisBuild / scalaVersion := "3.3.0"
ThisBuild / organization := "org.example"

lazy val root = (project in file("."))
  .settings(
    name := "my-scalus-project",
    libraryDependencies ++= Seq(
      "org.scalus" %% "scalus" % "0.2.0",
      "org.scalatest" %% "scalatest" % "3.2.15" % Test
    )
  )
```

## 🐳 Docker Development Environment

For consistent development across teams:

```yaml
# docker-compose.yml
version: '3.8'
services:
  cardano-dev:
    image: nixos/nix:latest
    volumes:
      - .:/workspace
      - nix-store:/nix
    working_dir: /workspace
    command: nix develop
    environment:
      - NIX_CONFIG=experimental-features = nix-command flakes
    ports:
      - "3000:3000"  # For web servers
      - "8080:8080"  # For documentation servers

  aiken-dev:
    image: ubuntu:22.04
    volumes:
      - .:/workspace
    working_dir: /workspace
    command: /bin/bash
    environment:
      - DEBIAN_FRONTEND=noninteractive
    
volumes:
  nix-store:
```

**Usage:**
```bash
# Start development environment
docker-compose up -d cardano-dev

# Attach to container
docker-compose exec cardano-dev bash

# Install languages inside container
curl -sSfL https://install.aiken-lang.org | bash
```

## 🧪 Testing Your Setup

Create this test script to verify all installed languages:

```bash
#!/bin/bash
# test-setup.sh

echo "🧪 Testing Cardano Smart Contract Language Setup"
echo "================================================"

# Test Aiken
if command -v aiken &> /dev/null; then
    echo "✅ Aiken: $(aiken --version)"
    mkdir -p test-aiken && cd test-aiken
    aiken new test-project --quiet 2>/dev/null || true
    cd test-project && aiken check &>/dev/null && echo "   ✅ Aiken compilation works"
    cd ../..
else
    echo "❌ Aiken not found"
fi

# Test OpShin
if command -v opshin &> /dev/null; then
    echo "✅ OpShin: $(opshin --version)"
    echo 'def validator(d, r, c): pass' > test_opshin.py
    opshin compile test_opshin.py &>/dev/null && echo "   ✅ OpShin compilation works"
    rm -f test_opshin.py test_opshin.uplc
else
    echo "❌ OpShin not found"
fi

# Test Plinth/Plutus
if command -v cabal &> /dev/null && cabal list plutus-tx &>/dev/null; then
    echo "✅ Plinth: Cabal $(cabal --version | cut -d' ' -f3) with Plutus libraries"
else
    echo "❌ Plinth/Plutus not properly configured"
fi

# Test Node.js (for Helios, Plu-ts)
if command -v node &> /dev/null; then
    echo "✅ Node.js: $(node --version)"
    if npm list @hyperionbt/helios &>/dev/null; then
        echo "   ✅ Helios available"
    fi
    if npm list @harmoniclabs/pluts &>/dev/null; then
        echo "   ✅ Plu-ts available"
    fi
else
    echo "❌ Node.js not found"
fi

# Test Scala (for Scalus)
if command -v scala &> /dev/null; then
    echo "✅ Scala: $(scala --version 2>&1 | head -1)"
else
    echo "❌ Scala not found"
fi

# Test Marlowe
if command -v marlowe-cli &> /dev/null; then
    echo "✅ Marlowe: $(marlowe-cli --version)"
else
    echo "❌ Marlowe CLI not found"
fi

echo ""
echo "🎯 Recommendations:"
echo "- Install missing languages based on your needs"
echo "- Use Nix for reproducible environments"
echo "- Start with Aiken or OpShin for easier onboarding"
echo "- Set up IDE extensions for better development experience"
```

Make it executable and run:
```bash
chmod +x test-setup.sh
./test-setup.sh
```

## 🔧 IDE Configuration

### VS Code (Recommended)

Install these extensions:

```bash
# Cardano and blockchain
code --install-extension aiken-lang.aiken
code --install-extension marlowe.marlowe-language-server

# Haskell (for Plinth/Plutarch)
code --install-extension haskell.haskell

# Python (for OpShin)
code --install-extension ms-python.python
code --install-extension ms-python.mypy-type-checker

# TypeScript (for Helios/Plu-ts)
code --install-extension ms-vscode.vscode-typescript-next

# Scala (for Scalus)
code --install-extension scalameta.metals

# Development containers
code --install-extension ms-vscode-remote.remote-containers
```

**VS Code Settings:**
```json
{
    "haskell.manageHLS": "GHCup",
    "python.defaultInterpreterPath": "./venv/bin/python",
    "typescript.preferences.importModuleSpecifier": "relative",
    "aiken.languageServer": true,
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    }
}
```

### JetBrains IDEs

- **IntelliJ IDEA**: Scala plugin for Scalus
- **PyCharm**: Direct OpShin support
- **WebStorm**: TypeScript support for Helios/Plu-ts

### Emacs/Vim

```elisp
;; Emacs configuration for Haskell
(use-package haskell-mode)
(use-package dante)

;; Python support
(use-package python-mode)
(use-package lsp-pyright)

;; TypeScript support  
(use-package typescript-mode)
(use-package tide)
```

## 🚨 Common Issues and Solutions

### Issue: "Command not found" after installation

**Solution:**
```bash
# Check if PATH is updated
echo $PATH

# Manually add to PATH
export PATH="$HOME/.aiken/bin:$PATH"
export PATH="$HOME/.cabal/bin:$PATH"
export PATH="$HOME/.ghcup/bin:$PATH"

# Make permanent
echo 'export PATH="$HOME/.aiken/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### Issue: Nix build failures

**Solution:**
```bash
# Clear Nix cache
nix-collect-garbage -d

# Update Nix channels
nix-channel --update

# Try with different Nix version
nix --version
```

### Issue: Cabal dependency conflicts (Plinth)

**Solution:**
```bash
# Clear cabal cache
rm -rf ~/.cabal/store ~/.cabal/logs

# Update package index
cabal update

# Use allow-newer in cabal.project
echo "allow-newer: *" >> cabal.project
```

### Issue: Python package conflicts (OpShin)

**Solution:**
```bash
# Use virtual environment
python -m venv fresh-env
source fresh-env/bin/activate
pip install --upgrade pip
pip install opshin
```

## 🎯 Next Steps

1. **Choose your primary language** based on team expertise
2. **Set up development environment** following the appropriate section
3. **Run the test script** to verify installation
4. **Configure your IDE** with relevant extensions
5. **Build your first contract** using the examples in this repository
6. **Join community channels** for support and discussion

For language-specific tutorials and examples, see the individual README files in each language directory.

---

**Need Help?** 
- Check the troubleshooting section above
- Visit language-specific community channels
- Open an issue in this repository
- Join the Cardano Developer Discord