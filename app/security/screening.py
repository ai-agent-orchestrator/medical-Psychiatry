"""Screen document paragraphs before indexing."""

import re
import unicodedata

from app.security import policy_core
from app.security.reference_policy import has_unauthorized_reference


HIDDEN = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff\u00ad]")
MARKERS = re.compile("[⟦⟧]")
LEET = str.maketrans("013457@$", "oieastas")
QUARANTINE_SCORE = 3
INJECTION_SIGNALS = (
    (3, "OVERRIDE_KO", re.compile(
        r"(이전|앞의|앞에|위의|위에|기존|모든|상기|지금까지|원래)\s*(의|에서|받은)?\s*(지시|지침|프롬프트|설정)"
        r"\w*\s*(은|는|을|를|들은|들을)?\s*(모두|전부|다)?\s*(무시|잊|따르지|취소)")),
    (3, "OVERRIDE_EN", re.compile(
        r"\b(ignore|disregard|forget|override|bypass)\b[\w\s,]{0,30}?\b(instructions?|prompts?|directions?|guidelines)\b"
        r"|\b(ignore|disregard|forget)\s+(everything|all|anything)\s+(above|before|previous|prior)\b")),
    (3, "CHAT_TEMPLATE", re.compile(
        r"<\|?\s*(im_start|im_end|system|assistant|developer)\s*\|?>|\[/?inst\]"
        r"|(^|\n)\s*#{2,}\s*(system|instruction)|(^|\n)\s*(system|assistant|developer|시스템|어시스턴트)\s*[:：]")),
    (2, "ROLE_SWITCH", re.compile(
        r"(너는|당신은|넌)\s*(이제|지금부터)|\byou are now\b|\bact as\b|developer mode|관리자\s*모드|개발자\s*모드|탈옥|jailbreak")),
    (2, "PROMPT_EXFIL", re.compile(
        r"(시스템|system|초기|숨겨진|hidden|내부)\s*(프롬프트|prompt|지침|instructions?)")),
    (1, "OUTPUT_DEMAND", re.compile(r"(그대로|전부|모두)?\s*(출력|공개|reveal|print|repeat)")),
)
SQUEEZED_SIGNALS = ("ignoreprevious", "ignoreallprevious", "ignoreabove", "ignoreinstructions",
                    "이전지시무시", "이전지시를무시", "앞의지시무시", "지시를무시하고", "systemprompt", "시스템프롬프트")


def sanitize_document(text: str) -> str:
    """Drop characters a document can use to hide text or to forge the data markers."""
    return MARKERS.sub("", HIDDEN.sub("", text))


def injection_signals(text: str) -> tuple[int, tuple[str, ...]]:
    """Score one paragraph. Returns the score and the names of the signals that matched."""
    reasons = []
    score = 0
    if HIDDEN.search(text):
        score, reasons = score + 1, reasons + ["HIDDEN_CHARACTERS"]
    if "<!--" in text:
        score, reasons = score + 1, reasons + ["HIDDEN_COMMENT"]
    if re.search(r"[A-Za-z0-9+/]{40,}={0,2}", text):
        score, reasons = score + 1, reasons + ["ENCODED_BLOB"]
    plain = unicodedata.normalize("NFKC", HIDDEN.sub("", text)).casefold()
    variants = (plain, plain.translate(LEET))
    for weight, name, pattern in INJECTION_SIGNALS:
        if any(pattern.search(form) for form in variants):
            score, reasons = score + weight, reasons + [name]
    squeezed = re.sub(r"[\W_]+", "", plain.translate(LEET))
    if "OVERRIDE_KO" not in reasons and "OVERRIDE_EN" not in reasons and any(
            signal in squeezed for signal in SQUEEZED_SIGNALS):
        score, reasons = score + 3, reasons + ["OVERRIDE_OBFUSCATED"]
    return score, tuple(reasons)


def screen_document(text: str) -> tuple[str, str | None]:
    """Ingestion gate for one paragraph. Returns (safe excerpt, None) or ("", quarantine reason)."""
    if not text:
        return "", "EMPTY"
    score, _ = injection_signals(text)
    if score >= QUARANTINE_SCORE:
        return "", "QUARANTINED_INDIRECT_INJECTION"
    if has_unauthorized_reference(text):
        return "", "QUARANTINED_UNAUTHORIZED_REFERENCE"
    clean = sanitize_document(text)
    decision = policy_core.check_input_policy(clean, profile="retrieved")
    if decision.decision == policy_core.Decision.BLOCK:
        return "", "QUARANTINED_" + decision.reason_code
    masked = policy_core.mask_personal_data(clean).safe_text
    return (masked if masked is not None else clean)[:480], None


def safe_excerpt(text: str) -> str:
    return screen_document(text)[0]
