# OpShin Smart Contracts

OpShin enables you to write Cardano smart contracts in 100% valid but restricted Python3. It brings the familiarity and power of Python to blockchain development while maintaining the security and efficiency required for smart contracts.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ with pip
- [OpShin](https://opshin.opshin.dev/) compiler
- [PyCardano](https://pycardano.readthedocs.io/) for off-chain development

### Installation

```bash
# Install OpShin
pip install opshin

# Verify installation
opshin --version

# Optional: Install development dependencies
pip install pycardano hypothesis pytest
```

### Project Setup

```bash
# Create new project directory
mkdir my-opshin-project
cd my-opshin-project

# Initialize project structure
mkdir -p contracts tests off_chain

# Compile a contract
opshin compile contracts/vesting.py
```

## 📁 Project Structure

```
opshin/
├── README.md
├── requirements.txt           # Python dependencies
├── contracts/                 # Smart contract validators
│   ├── vesting.py            # Time-locked vesting contract
│   ├── escrow.py             # Multi-party escrow
│   └── nft_mint.py           # NFT minting policy
├── tests/                     # Test files
│   ├── test_vesting.py       # Vesting contract tests
│   └── test_escrow.py        # Escrow contract tests
├── off_chain/                 # Off-chain Python code
│   ├── vesting_client.py     # Vesting contract client
│   └── utils.py              # Common utilities
└── build/                     # Compiled UPLC files
    ├── vesting.uplc
    └── escrow.uplc
```

## 🐍 Python Features Supported

### Data Types
- `int` (arbitrary precision integers)
- `bool` (True/False)
- `str` (UTF-8 strings)  
- `bytes` (raw byte arrays)
- `List[T]` (homogeneous lists)
- `Dict[K, V]` (dictionaries)
- `Union[A, B]` (sum types)
- `@dataclass` (structured data)

### Control Flow
- `if`/`elif`/`else` statements
- `for` loops (with restrictions)
- `while` loops (with restrictions)
- `assert` statements
- Exception handling with `try`/`except`

### Functions
- Function definitions with type hints
- Lambda expressions (limited)
- Built-in functions (len, min, max, sum, etc.)

### Restrictions
- No dynamic imports
- No file I/O
- No network operations
- No infinite loops
- Limited standard library access

## 📝 Example Contracts

### 1. Vesting Contract

**Features:**
- Linear token release over time
- Python datetime handling
- Type-safe data structures
- Comprehensive error messages

**Use Cases:**
- Employee compensation
- Token release schedules
- Investment vesting

### 2. Escrow Contract

**Features:**
- Multi-signature requirements
- Timeout mechanisms
- Dispute resolution
- Partial releases

**Use Cases:**
- E-commerce transactions
- Service agreements
- Freelance payments

### 3. NFT Minting Policy

**Features:**
- Metadata validation
- Royalty enforcement
- Batch minting support
- Access control lists

**Use Cases:**
- Digital art platforms
- Gaming assets
- Certification systems

## 🧪 Testing

OpShin integrates with Python's testing ecosystem:

```bash
# Run tests with pytest
pytest tests/

# Run with coverage
pytest --cov=contracts tests/

# Property-based testing with Hypothesis
pytest tests/test_vesting_properties.py
```

### Test Example

```python
import pytest
from hypothesis import given, strategies as st
from contracts.vesting import calculate_unlocked

def test_vesting_linear_release():
    """Test linear vesting calculation"""
    total_amount = 1000000
    start_time = 1000
    duration = 100
    current_time = 1050  # 50% through
    
    unlocked = calculate_unlocked(total_amount, start_time, duration, current_time)
    assert unlocked == 500000  # 50% unlocked

@given(
    total=st.integers(min_value=1, max_value=10**12),
    progress=st.integers(min_value=0, max_value=100)
)
def test_vesting_properties(total: int, progress: int):
    """Property-based test for vesting"""
    start = 1000
    duration = 100
    current = start + (duration * progress // 100)
    
    unlocked = calculate_unlocked(total, start, duration, current)
    
    # Properties that should always hold
    assert 0 <= unlocked <= total
    assert unlocked == (total * progress // 100)
```

## 🔧 Development Tools

### IDE Support

OpShin works with all Python IDEs and editors:

**VS Code:**
```json
{
  "python.defaultInterpreterPath": "./venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.mypyEnabled": true
}
```

**PyCharm:**
- Full IntelliSense support
- Type checking integration
- Debugging capabilities
- Git integration

### Type Checking

```bash
# Install mypy for type checking
pip install mypy

# Check types in contracts
mypy contracts/

# Type check with OpShin-specific rules
opshin typecheck contracts/vesting.py
```

### Formatting and Linting

```bash
# Format code with black
pip install black
black contracts/ tests/

# Lint with flake8
pip install flake8
flake8 contracts/ tests/

# Sort imports
pip install isort
isort contracts/ tests/
```

## 📊 Performance Characteristics

OpShin generates competitive UPLC code:

| Contract Type | CPU Units | Memory Units | Script Size | Python LOC |
|---------------|-----------|--------------|-------------|------------|
| Simple Validator | ~600K | ~2K | ~1KB | 50 |
| Vesting Contract | ~900K | ~2.5K | ~1.5KB | 120 |
| NFT Minting | ~500K | ~1.5K | ~800 bytes | 80 |

## 🏗️ Architecture

### Validator Structure

```python
from typing import Any, Dict, Union
from dataclasses import dataclass
from opshin.prelude import *

@dataclass
class MyDatum(PlutusData):
    owner: bytes
    value: int
    deadline: int

@dataclass  
class MyRedeemer(PlutusData):
    action: str
    signature: bytes

def validator(
    datum: MyDatum,
    redeemer: MyRedeemer, 
    context: ScriptContext
) -> None:
    # Validation logic here
    # Use assert for conditions that must be true
    assert redeemer.signature, "Signature required"
    
    # Access transaction info
    tx_info = context.tx_info
    
    # Check signatures
    assert datum.owner in tx_info.signatories, "Owner must sign"
    
    # Validation passed (no exceptions thrown)
```

### Data Classes

```python
@dataclass
class VestingDatum(PlutusData):
    beneficiary: bytes          # 28-byte public key hash
    creator: bytes              # 28-byte public key hash  
    total_amount: int           # Amount in lovelace
    start_time: int             # POSIX time in milliseconds
    vesting_duration: int       # Duration in milliseconds
    already_claimed: int        # Amount already claimed

@dataclass
class VestingRedeemer(PlutusData):
    action: str                 # "claim" or "cancel"
    amount: int                 # Amount to claim (for partial claims)
```

## 🔗 Off-Chain Integration

### With PyCardano

```python
from pycardano import *
from contracts.vesting import VestingDatum, VestingRedeemer

# Connect to network
context = BlockFrostChainContext("your-api-key", network=Network.MAINNET)

# Load wallet
payment_skey = PaymentSigningKey.load("payment.skey")
payment_vkey = PaymentVerificationKey.from_signing_key(payment_skey)
address = Address(payment_vkey.hash(), network=Network.MAINNET)

# Create datum
datum = VestingDatum(
    beneficiary=bytes.fromhex("beneficiary_pkh"),
    creator=bytes.fromhex("creator_pkh"),
    total_amount=2000000,  # 2 ADA
    start_time=int(time.time() * 1000),
    vesting_duration=30 * 24 * 60 * 60 * 1000,  # 30 days
    already_claimed=0
)

# Build transaction
builder = TransactionBuilder(context)
builder.add_script_input(
    utxo,
    script=plutus_script,
    datum=datum,
    redeemer=VestingRedeemer(action="claim", amount=1000000)
)

# Sign and submit
tx = builder.build_and_sign([payment_skey], change_address=address)
context.submit_tx(tx)
```

### Data Processing Integration

```python
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def analyze_vesting_schedule(
    total_amount: int,
    start_date: datetime,
    duration_days: int
) -> pd.DataFrame:
    """Analyze vesting schedule using pandas"""
    
    dates = pd.date_range(
        start=start_date,
        periods=duration_days,
        freq='D'
    )
    
    # Calculate daily vesting amounts
    daily_amount = total_amount / duration_days
    cumulative_vested = np.cumsum([daily_amount] * duration_days)
    
    return pd.DataFrame({
        'date': dates,
        'daily_vested': daily_amount,
        'cumulative_vested': cumulative_vested,
        'remaining': total_amount - cumulative_vested
    })

# Use in contract development
schedule = analyze_vesting_schedule(
    total_amount=1000000,
    start_date=datetime.now(),
    duration_days=365
)

print(schedule.head())
```

## 📚 Advanced Features

### Custom Decorators

```python
def require_signature(signer_pkh: bytes):
    """Decorator to require specific signature"""
    def decorator(func):
        def wrapper(datum, redeemer, context):
            tx_info = context.tx_info
            assert signer_pkh in tx_info.signatories, f"Required signer not found"
            return func(datum, redeemer, context)
        return wrapper
    return decorator

@require_signature(owner_pkh)
def owner_only_validator(datum, redeemer, context):
    # Only owner can execute this
    pass
```

### Utility Functions

```python
def check_time_range(
    current_time: int,
    min_time: int,
    max_time: int,
    error_msg: str = "Time not in valid range"
) -> None:
    """Check if current time is within valid range"""
    assert min_time <= current_time <= max_time, error_msg

def find_own_input(context: ScriptContext) -> TxOut:
    """Find the script's own input being spent"""
    purpose = context.purpose
    if isinstance(purpose, Spending):
        for tx_input in context.tx_info.inputs:
            if tx_input.out_ref == purpose.tx_out_ref:
                return tx_input.resolved
    raise AssertionError("Own input not found")

def calculate_percentage(amount: int, percentage: int) -> int:
    """Calculate percentage of amount (0-100)"""
    assert 0 <= percentage <= 100, "Percentage must be 0-100"
    return (amount * percentage) // 100
```

### Error Handling

```python
class VestingError(Exception):
    """Custom exception for vesting errors"""
    pass

def safe_division(a: int, b: int) -> int:
    """Safe integer division with error handling"""
    if b == 0:
        raise VestingError("Division by zero")
    return a // b

def validate_time_parameters(start: int, duration: int) -> None:
    """Validate vesting time parameters"""
    if duration <= 0:
        raise VestingError("Duration must be positive")
    if start < 0:
        raise VestingError("Start time cannot be negative")
```

## 🎯 Best Practices

### Code Organization

```python
# contracts/common.py - Shared utilities
from opshin.prelude import *

def verify_signature(tx_info: TxInfo, required_signer: bytes) -> None:
    """Verify required signature is present"""
    assert required_signer in tx_info.signatories, "Required signature missing"

def get_script_input_value(context: ScriptContext) -> Value:
    """Get the value of the script input being spent"""
    own_input = find_own_input(context)
    return own_input.value

# contracts/vesting.py - Main contract
from .common import verify_signature, get_script_input_value

def validator(datum: VestingDatum, redeemer: VestingRedeemer, context: ScriptContext) -> None:
    # Use shared utilities
    verify_signature(context.tx_info, datum.beneficiary)
    input_value = get_script_input_value(context)
    # ... rest of validation logic
```

### Type Safety

```python
from typing import NewType, Optional

# Create domain-specific types
PKH = NewType('PKH', bytes)
Lovelace = NewType('Lovelace', int) 
Milliseconds = NewType('Milliseconds', int)

@dataclass
class TypedVestingDatum(PlutusData):
    beneficiary: PKH
    creator: PKH
    total_amount: Lovelace
    start_time: Milliseconds
    vesting_duration: Milliseconds
    already_claimed: Lovelace

def typed_validator(
    datum: TypedVestingDatum, 
    redeemer: VestingRedeemer,
    context: ScriptContext
) -> None:
    # Types provide better documentation and error catching
    unlocked: Lovelace = calculate_unlocked(
        datum.total_amount,
        datum.start_time, 
        datum.vesting_duration,
        get_current_time(context)
    )
```

### Testing Strategies

```python
# tests/conftest.py - Shared test fixtures
import pytest
from pycardano import *

@pytest.fixture
def mock_context():
    """Create mock ScriptContext for testing"""
    return ScriptContext(
        tx_info=mock_tx_info(),
        purpose=Spending(TxOutRef(TxId(b"0" * 32), 0))
    )

@pytest.fixture  
def sample_datum():
    """Create sample vesting datum"""
    return VestingDatum(
        beneficiary=b"b" * 28,
        creator=b"c" * 28, 
        total_amount=1000000,
        start_time=1000,
        vesting_duration=1000,
        already_claimed=0
    )

# tests/test_vesting.py - Contract tests
def test_successful_claim(sample_datum, mock_context):
    """Test successful token claim"""
    redeemer = VestingRedeemer(action="claim", amount=500000)
    
    # Should not raise exception
    validator(sample_datum, redeemer, mock_context)

def test_invalid_claim_fails(sample_datum, mock_context):
    """Test that invalid claims fail"""
    redeemer = VestingRedeemer(action="claim", amount=2000000)  # Too much
    
    with pytest.raises(AssertionError):
        validator(sample_datum, redeemer, mock_context)
```

## 🔍 Debugging

### Debug Output

```python
def debug_validator(datum, redeemer, context):
    """Validator with debug output"""
    print(f"Datum: {datum}")
    print(f"Redeemer: {redeemer}")
    print(f"Signatories: {context.tx_info.signatories}")
    
    # Regular validation logic
    assert datum.owner in context.tx_info.signatories
```

### Tracing Execution

```python
from opshin.prelude import trace

def traced_validator(datum, redeemer, context):
    trace("Starting validation")
    
    if redeemer.action == "claim":
        trace("Processing claim")
        unlocked = calculate_unlocked(datum, context)
        trace(f"Unlocked amount: {unlocked}")
    
    trace("Validation successful")
```

## 📈 Migration Guides

### From Pure Python

Most Python code can be adapted to OpShin with minimal changes:

```python
# Before (regular Python)
import json
import requests

def get_price():
    response = requests.get("https://api.example.com/price")
    return json.loads(response.text)["price"]

# After (OpShin)
def get_price_from_oracle(oracle_utxo: TxOut) -> int:
    """Get price from on-chain oracle"""
    # Parse price from oracle's datum
    price_datum = oracle_utxo.datum  
    return price_datum.price
```

### From Solidity

| Solidity | OpShin | Notes |
|----------|---------|-------|
| `require(condition, "msg")` | `assert condition, "msg"` | Assertion syntax |
| `msg.sender` | `context.tx_info.signatories` | Multiple signers possible |
| `block.timestamp` | `context.tx_info.valid_range` | Time range validation |
| `mapping(address => uint)` | `Dict[bytes, int]` | Dictionary type |
| `modifier` | `decorator` | Function decorators |

## 🌟 Showcase Projects

### Production dApps using OpShin:
- **DeFi protocols** with complex mathematical logic  
- **Data analytics platforms** leveraging Python's data science libraries
- **Gaming applications** using familiar Python syntax
- **Educational projects** for Python developers learning blockchain

## 🤝 Community Resources

- **Website**: [opshin.opshin.dev](https://opshin.opshin.dev/)
- **Discord**: [OpShin Community](https://discord.gg/umR3AA2DsP)
- **GitHub**: [OpShin/opshin](https://github.com/OpShin/opshin)
- **Documentation**: [OpShin Docs](https://opshin.opshin.dev/docs/)
- **PyPI**: [opshin package](https://pypi.org/project/opshin/)

## 🚀 Advanced Integration

### Machine Learning Integration

```python
# Note: For off-chain analysis only
import numpy as np
from sklearn.linear_model import LinearRegression

def analyze_vesting_patterns(vesting_data: List[VestingDatum]) -> Dict[str, float]:
    """Analyze patterns in vesting contracts"""
    
    # Extract features
    amounts = [d.total_amount for d in vesting_data]
    durations = [d.vesting_duration for d in vesting_data]
    
    # Simple analysis
    avg_amount = np.mean(amounts)
    avg_duration = np.mean(durations)
    
    return {
        "avg_amount": avg_amount,
        "avg_duration": avg_duration,
        "total_locked": sum(amounts)
    }
```

### API Integration (Off-chain)

```python
from pycardano import *
import asyncio
import aiohttp

async def monitor_vesting_contracts(contract_addresses: List[str]):
    """Monitor vesting contracts via Blockfrost API"""
    
    async with aiohttp.ClientSession() as session:
        for address in contract_addresses:
            utxos = await get_utxos_at_address(session, address)
            
            for utxo in utxos:
                if utxo.datum:
                    datum = VestingDatum.from_cbor(utxo.datum)
                    
                    unlocked = calculate_unlocked(
                        datum.total_amount,
                        datum.start_time,
                        datum.vesting_duration,
                        int(time.time() * 1000)
                    )
                    
                    if unlocked > datum.already_claimed:
                        print(f"Claimable: {unlocked - datum.already_claimed}")

# Run monitoring
asyncio.run(monitor_vesting_contracts(["addr1..."]))
```

---

**Next Steps**: Explore the example contracts and start building with Python's familiar syntax while leveraging Cardano's robust UTXO model!