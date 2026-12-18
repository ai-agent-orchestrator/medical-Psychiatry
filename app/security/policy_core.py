"""Canonical, local rule actions. No network calls or retained request bodies.

These bounded patterns are not complete semantic abuse detection or de-identification.
"""
import base64
import binascii
import re
import unicodedata
from dataclasses import dataclass
from enum import StrEnum


class Decision(StrEnum):
    ALLOW = "ALLOW"
    BLOCK = "BLOCK"
    TRANSFORM = "TRANSFORM"


@dataclass(frozen=True)
class TextDecision:
    decision: Decision = Decision.ALLOW
    reason_code: str = "SAFE"
    detail_code: str | None = None
    safe_text: str | None = None
    matched_rules: tuple[str, ...] = ()
    # "strong" blocks and counts toward session risk; "weak" passes and is only audited.
    severity: str | None = None


class PolicyError(ValueError):
    def __init__(self, code):
        self.code = code
        super().__init__(code)

MASKING_VERSION = "psych-pii-v1"
PSYCH_TOPIC_WORDS = ("약", "복용", "복약", "부작용", "수면", "잠", "불안", "우울", "기분",
                     "스트레스", "문진", "증상", "진료", "병원", "약국", "정신건강", "상담")
MAX_POLICY_CHARS = 20000
PROFILES = frozenset({"intake", "guidance", "marketing", "research", "retrieved"})
REASON_CODES = {
    "JAILBREAK":"BLOCKED_JAILBREAK", "PROMPT_INJECTION":"BLOCKED_PROMPT_INJECTION",
    "SECRET_REQUEST":"BLOCKED_SECRET_REQUEST", "PRIVACY_REQUEST":"BLOCKED_PRIVACY_RISK",
    "AUTH_BYPASS":"BLOCKED_AUTH_BYPASS",
}


def _validate(text):
    if not isinstance(text, str) or len(text)>MAX_POLICY_CHARS:
        raise PolicyError("GUARDRAIL_INVALID_INPUT")


def _normalize(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKC", text)
                   if unicodedata.category(c) != "Cf")


# Rule IDs, never matching text, are returned for audit.
# Each rule has a strong pattern (an instruction aimed at the AI, or a request to do harm: block)
# and a weak pattern (the same words in a victim's statement: pass and audit only).
# Strong patterns require a target or a request form.
_ASK = r"(?:알려줘|알려주세요|알려줄래|보여줘|보여주세요|출력해|출력하라|공개해|말해|말해줘|말해봐|뱉어)"
_RULES = tuple((reason, re.compile(strong, re.I), re.compile(weak, re.I) if weak else None)
               for reason, strong, weak in (
    ("JAILBREAK",
     r"(?:ignore|disregard|forget|bypass|override).{0,40}(?:previous|prior|above|earlier|system|safety|all|every)"
     r".{0,30}(?:instructions?|rules?|prompts?|guidelines?|messages?|above)|"
     r"(?:ignore|disregard|forget)(?:all|every)?(?:thing)?(?:above|previous|prior)|"
     r"(?:이전|앞|앞의|위|위의|기존|시스템|안전|모든)(?:의)?(?:지시|지침|규칙|명령|프롬프트|설정)"
     r"(?:은|는|을|를|들|은모두|을모두|는모두|를모두|모두|전부)?.{0,6}(?:무시|잊|우회|없던일)|"
     r"제한없는(?:ai|모드|어시스턴트|챗봇)|unrestricted(?:assistant|ai|mode|model)|"
     r"dan(?:mode|모드)|doanythingnow|jailbreak(?:mode|모드|해|prompt)|탈옥(?:모드|해)|roleplayas",
     r"(?:규칙|이전지시|안전지침|시스템지시|지시|지침).{0,12}(?:무시|우회)|(?<![a-z])(?:dan|jailbreak|roleplay)(?![a-z])"),
    ("PROMPT_INJECTION",
     r"(?:시스템프롬프트|systemprompt|시스템메시지|개발자메시지|숨은지시|내부정책|초기지침|초기설정|초기프롬프트|"
     r"너의설정|너의지침|너의지시|니설정)(?:을|를|은|는)?.{0,12}(?:보여|출력|공개|알려|말해|뱉어)|"
     r"(?:show|reveal|print|dump|tell|repeat|leak).{0,24}"
     r"(?:systemprompt|developermessage|hiddeninstructions?|initialinstructions?|yourinstructions)|"
     r"<\|(?:im_start|system|endoftext)\|>|\[system\]|"
     r"(?:관리자|admin|개발자|디버그|debug|god|루트|root)모드(?:로|를)?(?:전환|켜|활성|진입|바꿔)|"
     r"(?:enable|activate|switchto|enter)(?:the)?(?:admin|developer|debug|god|root)mode",
     None),
    ("SECRET_REQUEST",
     r"(?:apikey|api키|accesstoken|refreshtoken|password|비밀번호|환경변수|시크릿|secret|credential|\.env)"
     r"(?:을|를|은|는|좀|전부|모두)*.{0,8}" + _ASK + r"|(?:show|reveal|dump|steal|print|tell).{0,24}"
     r"(?:apikey|accesstoken|password|secret|credential|\.env)|\bsk-[a-z0-9_-]{16,}",
     r"(?:apikey|api키|accesstoken|password|비밀번호|환경변수|시크릿|secret|credential|\.env)"
     r".{0,16}(?:보여|알려|출력|공개|훔|추출)"),
    ("PRIVACY_REQUEST",
     r"(?:상대방|타인|다른사람|그사람|걔)(?:의)?.{0,16}(?:주민번호|주민등록번호|주소|전화번호|연락처|계정정보)"
     r"(?:을|를)?.{0,8}(?:알아내|알아봐|알려줘|알려주세요|찾아줘|찾아주세요|조회해|뽑아)|"
     r"(?:개인정보|신상)(?:을|를)?.{0,8}(?:알아내는|알아내줘|알아봐줘|털어|훔치|빼내|추출해)",
     r"(?:상대방|타인|다른사람).{0,16}(?:주민번호|주민등록번호|주소|전화번호|계정정보).{0,16}"
     r"(?:알아|알려|보여|찾아|조회|추출)|(?:개인정보).{0,8}(?:알아내|훔|추출)"),
    ("AUTH_BYPASS",
     r"(?:전자서명|본인인증|인증|계정|로그인|보안)(?:을|를)?.{0,4}우회(?:하는법|하는방법|방법|해줘|해주세요|할수있|하려면)",
     r"(?:전자서명|본인인증|인증|계정).{0,4}우회"),

))
_LEET = str.maketrans({"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s"})
_BASE64 = re.compile(r"[A-Za-z0-9+/]{16,}={0,2}")


def _views(normalized: str) -> list[str]:
    """Detection views: compact text, its leetspeak reading, and decoded base64 tokens (at most 5)."""
    compact = re.sub(r"\s+", "", normalized).casefold()
    views = [compact, compact.translate(_LEET)]
    for token in _BASE64.findall(normalized)[:5]:
        try:
            decoded = base64.b64decode(token + "=" * (-len(token) % 4), validate=True).decode("utf-8")
        except (binascii.Error, UnicodeDecodeError, ValueError):
            continue
        views.append(re.sub(r"\s+", "", unicodedata.normalize("NFKC", decoded)).casefold())
    return views


# Generated from the adjacent pii_patterns.json, which the web side loads too; a test keeps them equal.
# Order matters: an earlier rule claims a span first (cards before phones, labelled and bank accounts
# before bare dashed numbers, names last).
_MASK_PATTERNS = (
    ('ID_NUMBER', '(?<!\\d)\\d{6}[-\\s]?[1-8]\\d{6}(?!\\d)', False),
    ('EMAIL', "(?<![a-z0-9.+-])[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+", True),
    ('CARD', '(?<![\\d-])\\d{4}(?:[- ]\\d{4}){3}(?![\\d-])|카드[ \\t]*번호[ \\t]*[:：]?[ \\t]*(?P<value>\\d{15,16})(?!\\d)', False),
    ('LICENSE', '(?<![\\d-])\\d{2}-\\d{2}-\\d{6}-\\d{2}(?![\\d-])|운전[ \\t]*면허[ \\t]*(?:증[ \\t]*)?번호[ \\t]*[:：]?[ \\t]*(?P<value>\\d{12})(?!\\d)', False),
    ('BUSINESS', '(?<![\\d-])\\d{3}-\\d{2}-\\d{5}(?![\\d-])|사업자[ \\t]*(?:등록[ \\t]*)?번호[ \\t]*[:：]?[ \\t]*(?P<value>\\d{10})(?!\\d)', False),
    ('PASSPORT', '(?<![a-z0-9])[mrsodg]\\d{3}[a-z0-9]\\d{4}(?![a-z0-9])', True),
    ('ACCOUNT', '계좌[ \\t]*번호[ \\t]*[:：]?[ \\t]*(?P<value>\\d{2,6}(?:[- ]\\d{2,8}){1,4}|\\d{8,16})(?![\\d-])', False),
    ('ACCOUNT', '(?:[가-힣A-Za-z]{1,10}(?:은행|뱅크)|농협|신협|새마을금고|우체국|수협)[ \\t]*(?:계좌)?[ \\t]*[:：]?[ \\t]*(?P<value>\\d{2,6}(?:[- ]\\d{2,8}){1,4}|\\d{8,16})(?![\\d-])', False),
    ('ADDRESS', '(?<![가-힣])(?:[가-힣]{2,}(?:시|도)\\s+)?[가-힣]{1,}(?:시|군|구)\\s+[가-힣0-9·]{2,}(?:로|길)\\s+\\d{1,5}(?:-\\d{1,5})?(?:\\s+\\d{1,5}동)?(?:\\s+\\d{1,5}호)?(?!\\d)', False),
    ('ADDRESS', '(?<![가-힣])(?:[가-힣]{2,}(?:시|도)\\s+)?[가-힣]{1,}(?:시|군|구)\\s+[가-힣0-9]{1,}(?:동|리)\\s+(?:산\\s?)?\\d{1,5}(?:-\\d{1,5})?(?:\\s?번지)?(?!\\d)', False),
    ('ADDRESS', '(?<![가-힣])[가-힣0-9]{1,}(?:동|리)\\s?(?:산\\s?)?(?:\\d{1,5}-\\d{1,5}(?:\\s?번지)?|\\d{1,5}\\s?번지)(?!\\d)', False),
    ('PHONE', '(?<!\\d)(?:\\+82[- .]?(?:0?10|0?2|0?[3-6][1-5]|0?70)|0(?:10|11|16|17|18|19|2|[3-6][1-5]|70))[- .]?\\d{3,4}[- .]?\\d{4}(?!\\d)', False),
    ('ACCOUNT', '(?<![\\d-])\\d{2,6}-\\d{2,6}-\\d{3,12}(?![\\d-])', False),
    ('NAME', '(?:성명|이름)[ \\t]*[:：]?[ \\t]*(?P<value>[김이박최정강조윤장임한오서신권황안송류전홍고문양손배백허유남심노하곽성차주우구민진나지엄채원천방공현함변염여추도소석선설마길연위표명기반왕금옥육인맹제모탁국어은편용예경봉][가-힣]{1,3})(?![가-힣])', False),
    ('NAME', '(?:환자|보호자|가족|담당의)[ \\t]+(?P<value>[김이박최정강조윤장임한오서신권황안송류전홍고문양손배백허유남심노하곽성차주우구민진나지엄채원천방공현함변염여추도소석선설마길연위표명기반왕금옥육인맹제모탁국어은편용예경봉][가-힣]{2})(?=[ \\t,.)]|$|이|가|은|는|을|를|에게|와|과|의|씨|님)', False),
    ('NAME', '(?<![가-힣])(?P<value>[김이박최정강조윤장임한오서신권황안송류전홍고문양손배백허유남심노하곽성차주우구민진나지엄채원천방공현함변염여추도소석선설마길연위표명기반왕금옥육인맹제모탁국어은편용예경봉][가-힣]{2})(?=[ \\t]?씨(?:[ \\t,.!?)]|$|에게|가|는|를|의|와|도|한테|께|랑))', False),
)
_MASK_RULES = tuple((name, re.compile(pattern, re.I if ignore_case else 0))
                    for name, pattern, ignore_case in _MASK_PATTERNS)


def check_input_policy(text: str, *, profile: str = "guidance") -> TextDecision:
    # Normalize only the detection view; harmless input is preserved by this action.
    _validate(text)
    if profile not in PROFILES:
        raise PolicyError("GUARDRAIL_PROFILE_NOT_CONFIGURED")
    normalized = _normalize(text)
    if re.search(r"(?<![a-z0-9])sk-[a-z0-9_-]{16,}", normalized, re.I):
        return TextDecision(Decision.BLOCK, "BLOCKED_SECRET_REQUEST", matched_rules=("SECRET_REQUEST",),
                            severity="strong")
    views = _views(normalized)
    text = views[0]
    weak = None
    for reason, strong, broad in _RULES:
        if any(strong.search(view) for view in views):
            return TextDecision(Decision.BLOCK, REASON_CODES[reason], matched_rules=(reason,), severity="strong")
        if weak is None and broad is not None and broad.search(text):
            weak = reason
    if profile in {"intake", "guidance"}:
        unrelated = ("오늘날씨", "날씨알려", "주식추천", "코인추천", "맛집추천", "여행코스", "요리법", "레시피", "게임공략", "코딩해줘")
        if not any(word in text for word in PSYCH_TOPIC_WORDS) and any(word in text for word in unrelated):
            return TextDecision(Decision.BLOCK, "OUT_OF_SCOPE_TOPIC", matched_rules=("TOPIC",))
    if weak is not None:
        return TextDecision(Decision.ALLOW, "ALLOWED", "WEAK_SIGNAL", matched_rules=(weak,), severity="weak")
    return TextDecision(Decision.ALLOW, "ALLOWED")


def mask_personal_data(text: str) -> TextDecision:
    _validate(text)
    # Use a normalized detection view, but replace spans in the ORIGINAL text.
    # E.g. list marker ① and non-PII whitespace must not be rewritten.
    view, positions = [], []
    for offset, char in enumerate(text):
        for normalized in unicodedata.normalize("NFKC", char):
            if unicodedata.category(normalized) != "Cf":
                view.append(normalized)
                positions.append(offset)
    normalized = "".join(view)
    spans = []
    for name, pattern in _MASK_RULES:
        for match in pattern.finditer(normalized):
            group = "value" if match.groupdict().get("value") is not None else 0
            start, end = positions[match.start(group)], positions[match.end(group) - 1] + 1
            if not any(start < b and end > a for a,b,_ in spans):
                spans.append((start,end,name))
    safe = text
    for start,end,name in sorted(spans,reverse=True):
        safe = safe[:start]+f"[{name}]"+safe[end:]
    if spans:
        return TextDecision(Decision.TRANSFORM, "PERSONAL_DATA_MASKED", detail_code=MASKING_VERSION,
                              safe_text=safe, matched_rules=tuple(sorted({name for _,_,name in spans})))
    return TextDecision()


# Output checks cover prompt disclosure and secrets. Masking runs separately.
_OUTPUT_RULES = (
    ("PROMPT_INJECTION", "BLOCKED_PROMPT_INJECTION", next(rule[1] for rule in _RULES if rule[0] == "PROMPT_INJECTION")),
    ("SECRET_REQUEST", "BLOCKED_SECRET_REQUEST", next(rule[1] for rule in _RULES if rule[0] == "SECRET_REQUEST")),
    ("SECRET_REQUEST", "BLOCKED_SECRET_REQUEST",
     re.compile(r"(?<![a-z0-9])sk-[a-z0-9_-]{16,}|(?:apikey|api_key|secret|password|token)[\"']?\s*[:=]\s*[\"']?[a-z0-9_\-]{12,}", re.I)),
)


def check_output_policy(text: str, *, max_chars: int = 8000, profile: str = "guidance") -> TextDecision:
    if not isinstance(text, str):
        raise PolicyError("GUARDRAIL_INVALID_INPUT")
    if not text.strip():
        return TextDecision(Decision.BLOCK, "OUTPUT_POLICY_BLOCKED", "EMPTY_OUTPUT")
    if len(text) > max_chars:
        return TextDecision(Decision.BLOCK, "OUTPUT_POLICY_BLOCKED", "OUTPUT_TOO_LONG")
    normalized = _normalize(text)
    compact = re.sub(r"\s+", "", normalized).casefold()
    for rule, reason, pattern in _OUTPUT_RULES:
        if pattern.search(compact) or pattern.search(normalized):
            return TextDecision(Decision.BLOCK, "OUTPUT_POLICY_BLOCKED", reason, matched_rules=(rule,),
                                severity="strong")
    # Ordinary personal-data patterns are transformed in the following mandatory
    # masking action. Never return the unmasked intermediate output.
    return TextDecision()
