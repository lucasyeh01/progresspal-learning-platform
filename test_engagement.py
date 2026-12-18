from emotion.services.utils import compute_engagement

assert compute_engagement([]) == "high"
assert compute_engagement(["投入", "喜悅"]) == "high"
assert compute_engagement(["無聊"] * 5) == "low"
