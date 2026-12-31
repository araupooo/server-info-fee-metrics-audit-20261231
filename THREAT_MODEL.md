# Threat Model

| Threat | Mitigation | Case |
|---|---|---|
| Underpriced fee under load | load_factor scaling with ceiling | fee_double_load, fee_ceil_rounding |
| Trusting unsynced node | server_state gate | state_valid, state_invalid_rejected |
| Stale validated ledger | Freshness check | validated_fresh, validated_stale_detected |
| Malformed payload | Schema validation | payload_parse, malformed_rejected |
