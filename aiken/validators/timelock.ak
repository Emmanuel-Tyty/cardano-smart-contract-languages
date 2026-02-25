use aiken/interval
use aiken/list
use aiken/transaction.{ScriptContext, Transaction}
use aiken/transaction/value

/// Time-locked contract datum
pub type TimeLockDatum {
  /// Owner who can spend after deadline (as bytes)
  beneficiary: ByteArray,
  /// POSIX time (milliseconds) when funds can be spent
  deadline: Int,
  /// Amount locked (for tracking)
  amount: Int,
}

/// Simple redeemer
pub type TimeLockRedeemer {
  Unlock
}

/// Time-locked spending validator
validator timelock {
  spend(
    datum_opt: Option<TimeLockDatum>,
    _redeemer: TimeLockRedeemer,
    _output_reference: Data,
    ctx: ScriptContext,
  ) {
    expect Some(datum) = datum_opt
    let tx = ctx.transaction
    // 1. Check beneficiary signature
    let beneficiary_signed = tx.extra_signatories |> list.has(datum.beneficiary)
    // 2. Check that current time is after deadline
    let valid_range = tx.validity_range
    let after_deadline = interval.is_entirely_after(valid_range, datum.deadline)
    // 3. Optional: Validate input amount matches expected
    let purpose = ctx.purpose
    expect transaction.Spend(out_ref) = purpose
    // Find our own input
    expect Some(own_input) =
      tx.inputs
        |> list.find(fn(input) { input.output_reference == out_ref })
    let ada_amount = value.lovelace_of(own_input.output.value)
    let sufficient_value = ada_amount >= datum.amount
    beneficiary_signed && after_deadline && sufficient_value
  }

  else(_) {
    fail
  }
}
