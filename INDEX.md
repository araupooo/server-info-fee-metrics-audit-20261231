# Claim-to-Evidence Index

| Claim | Source | Case | Log line |
|---|---|---|---|
| Fee scaling | xrpl.org fee | fee_no_load, fee_double_load, fee_ceil_rounding | logs/run.log lines 1-3 |
| Server state gate | xrpl.org server_state | state_valid, state_invalid_rejected | lines 4-5 |
| Validated freshness | xrpl.org server_info | validated_fresh, validated_stale_detected | lines 6-7 |
| Payload validation | REPORT.md | payload_parse, malformed_rejected | lines 8-9 |

ALL_CHECKS_PASSED line 10. Reproduce python3 check_server_info.py
