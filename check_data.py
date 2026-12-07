
from candidate_data import load_candidates, load_audit_log

print("CURRENT CANDIDATE RECORDS:")
print(load_candidates())

print("\nCURRENT AUDIT HISTORY:")
print(load_audit_log())
