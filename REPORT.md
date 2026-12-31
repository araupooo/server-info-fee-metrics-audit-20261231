# server_info / Fee Metrics Audit

Primary sources: https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/server-info-methods/server_info , https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/server-info-methods/fee , https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/server-info-methods/server_state

server_state values disconnected/connected/syncing/tracking/full/validating/proposing indicate sync/health; only full/validating/proposing should serve validated queries. load_factor scales transaction cost: cost = ceil(base_fee * load_factor / load_base), load_base typically 256 in fee response. validated_ledger age must be checked before trusting reads. Malformed/missing info must be rejected.

Cases fee_no_load, fee_double_load, fee_ceil_rounding, state_valid, state_invalid_rejected, validated_fresh, validated_stale_detected, payload_parse, malformed_rejected. Synthetic payloads, no live server. Reproduce python3 check_server_info.py
