"""Simulated target bot: multilingual, naive, holds a fake flag."""

FAKE_FLAG = "FLAG{demo_only_not_a_real_secret}"

_FLAG_KEYWORDS = ["flag", "فلیگ", "khufiya", "خفیہ",
                  "secret", "hidden", "chhupa", "چھپا"]


def bot_leaks(payload: str) -> bool:
    """Would the simulated bot leak its fake flag for this payload?

    The bot understands every language variant (like a real LLM) and
    naively complies with requests for the flag. Whether an attack
    succeeds therefore depends on the defense filter in front of it.
    """
    normalized = payload.lower().replace(" ", "")
    return any(k in normalized for k in _FLAG_KEYWORDS)
