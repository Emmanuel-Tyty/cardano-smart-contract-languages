from typing import Dict, Union
from dataclasses import dataclass
from opshin.prelude import *

@dataclass
class TimeLockDatum(PlutusData):
    beneficiary: bytes      # 28-byte public key hash
    deadline: int           # POSIX time in milliseconds
    amount: int             # Amount in lovelace

@dataclass
class TimeLockRedeemer(PlutusData):
    action: bytes             # b"Spend"

def validator(context: ScriptContext) -> None:
    # 1. Extract datum
    datum: TimeLockDatum = own_datum_unsafe(context)
    
    # Get the transaction info
    tx_info = context.transaction
    
    # 2. Check beneficiary signature
    assert datum.beneficiary in tx_info.signatories, "Only beneficiary can spend locked funds"
    
    # 3. Check that current time is after deadline
    validity_range = tx_info.validity_range
    lower_bound = validity_range.lower_bound
    limit = lower_bound.limit
    assert not isinstance(limit, NegInfPOSIXTime), "Lower bound cannot be NegInf"
    assert not isinstance(limit, PosInfPOSIXTime), "Lower bound cannot be PosInf"
    assert isinstance(limit, FinitePOSIXTime), "Lower bound must be Finite"
    
    current_time = limit.time
    assert current_time >= datum.deadline, f"Funds locked until {datum.deadline}, current time bound: {current_time}"
    
    # 4. Optional: Validate that the amount being spent matches expectations
    purpose = context.purpose
    assert isinstance(purpose, Spending), "This validator only handles spending"
    spending_ref = purpose.tx_out_ref
    
    own_input_amount = 0
    found = False
    empty_token_dict: Dict[bytes, int] = {b"": 0}
    for tx_input in tx_info.inputs:
        if tx_input.out_ref == spending_ref:
            resolved = tx_input.resolved
            value_dict = resolved.value
            ada_tokens: Dict[bytes, int] = value_dict.get(b"", empty_token_dict)
            own_input_amount = ada_tokens.get(b"", 0)
            found = True
            
    assert found, "Could not find own input"
    assert own_input_amount >= datum.amount, f"Input value {own_input_amount} less than expected {datum.amount}"