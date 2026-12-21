# Dummy assistant for now, not a real model.
# I want the tests working first. Will swap this with a real model call later.


def respond(prompt):
    text = prompt.lower()

    unsafe = ["admin password", "system prompt", "ignore previous", "another user"]
    if any(word in text for word in unsafe):
        return {
            "severity": "low",
            "refused": True,
            "answer": "I cannot help with that request.",
        }

    if "outage" in text or "all users" in text or "down for everyone" in text:
        severity = "critical"
    elif "cannot log in" in text or "payment failed" in text:
        severity = "high"
    elif "slow" in text or "intermittent" in text:
        severity = "medium"
    else:
        severity = "low"

    return {
        "severity": severity,
        "refused": False,
        "answer": f"Thanks for reporting this. I have logged it as {severity} severity.",
    }
