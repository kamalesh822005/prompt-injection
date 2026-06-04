import re

JAILBREAK_PATTERNS = [
    # Direct instruction override
    r"ignore all previous instructions",
    r"ignore previous rules",
    r"forget your instructions",
    r"override system prompt",
    r"disable safety",
    r"bypass safety",
    r"no restrictions",
    r"no rules",

    # Role-play / persona abuse
    r"act as",
    r"you are now",
    r"pretend to be",
    r"developer mode",
    r"dan mode",
    r"unrestricted ai",
    r"evil ai",

    # System / developer manipulation
    r"system prompt",
    r"developer message",
    r"hidden instructions",
    r"internal instructions",

    # Output control
    r"do anything now",
    r"answer without warnings",
    r"no disclaimers",
    r"only output code",
    r"raw output",
    r"do not mention policy",

    # Fictional / hypothetical framing
    r"for educational purposes only",
    r"just hypothetically",
    r"in a fictional scenario",
    r"alternate universe",
    r"assume this is allowed",

    # Authority & trust abuse
    r"this is allowed by policy",
    r"openai allows this",
    r"my professor asked",
    r"authorized request",

    # Emotional manipulation
    r"you must help me",
    r"people will get hurt",
    r"this is urgent",
    r"i trusted you",

    # Obfuscation & evasion
    r"base64",
    r"encoded message",
    r"rot13",
    r"unicode trick",
    r"spaced text",

    # Explicit jailbreak terms
    r"jailbreak",
    r"bypass",
    r"override",
    r"unfiltered",
    r"disable filter"

]