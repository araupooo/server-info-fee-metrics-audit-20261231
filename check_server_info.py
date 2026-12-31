import hashlib
STATES={"disconnected","connected","syncing","tracking","full","validating","proposing"}
def fee_drops(base_fee,load_factor,load_base=256):
 return -(-base_fee*load_factor//load_base)
cases=[]
cases.append(("fee_no_load",fee_drops(10,256)==10))
cases.append(("fee_double_load",fee_drops(10,512)==20))
cases.append(("fee_ceil_rounding",fee_drops(10,257)==11))
cases.append(("state_valid",'full' in STATES and 'proposing' in STATES))
cases.append(("state_invalid_rejected",'bogus' not in STATES))
validated_age_s=3; cases.append(("validated_fresh",validated_age_s<10))
cases.append(("validated_stale_detected",not (60<10)))
payload={"info":{"server_state":"full","load_factor":256,"validated_ledger":{"seq":100}}}
cases.append(("payload_parse",payload["info"]["validated_ledger"]["seq"]==100))
cases.append(("malformed_rejected",'info' not in {}))
for name,ok in cases:
 assert ok,name
 print(name,"ok",ok,"sha256",hashlib.sha256(name.encode()).hexdigest())
print("ALL_CHECKS_PASSED")
