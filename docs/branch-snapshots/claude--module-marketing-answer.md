synthetic

# 브랜치 스냅샷: claude/module-marketing-answer

- 원격: `origin/claude/module-marketing-answer`
- 커밋: `311ca3832b761fde1760fe3aaa25dfe2d3a0ff9c`
- 수집일: 2026-11-19
- 합성 예시·설계 및 소스 보관본. 실제 환자 자료를 추가하지 않는다.
- 원문 안의 상대 링크는 원본 경로 기준이다. 코드는 실행하지 않는 기록이다.

## 원본 파일 목록

- `.gitignore`
- `CLAUDE.md`
- `README.md`
- `docs/DEVELOPMENT_DRAFT.md`
- `docs/DOMAIN_PACK_OVERVIEW.md`
- `docs/REGULATORY_QUESTIONS.md`
- `docs/VALIDATED_INSTRUMENTS.md`
- `docs/ideas/P-001-risk-signal-guard.md`
- `docs/ideas/P-002-expert-concepts.md`
- `docs/ideas/P-003-medication-timeline.md`
- `docs/ideas/P-004-session-delta.md`
- `docs/ideas/P-005-missing-info-questions.md`
- `docs/ideas/P-006-speaker-attribution.md`
- `docs/ideas/P-007-alert-fatigue.md`
- `docs/ideas/P-008-access-audit.md`
- `modules/marketing-answer/README.md`
- `modules/marketing-answer/pyproject.toml`
- `modules/marketing-answer/src/marketing_guard/__init__.py`
- `modules/marketing-answer/src/marketing_guard/marketing_core.py`
- `modules/marketing-answer/tests/test_marketing_guard.py`

---

## 원본: .gitignore

```text
# no patient data in git, ever
data/
*.real.*
*.masked.*
.runs/
.env*
__pycache__/
```

---

## 원본: CLAUDE.md

# 이 저장소를 여는 Claude·Codex에게

- 역할: 사용자 = CEO, Claude = CTO(설계·검수), Codex = 코더.
- **비공개, 상용 버전의 일부(R-036).** 정신과 도메인 팩 아이디어와 설계를 쌓는 곳이다. 공개 저장소·README·이슈·커밋 메시지에 옮기지 않는다(R-031).
- **실제 환자 자료 절대 금지.** 이름·병력·상담 내용 등 실제 자료는 마스킹된 것이라도 이 저장소에 넣지 않는다. 예시·시험 자료는 모두 지어낸 합성 문장이고, 파일 첫 줄에 `synthetic`을 쓴다. 비밀값·토큰·마스킹 사전·매핑도 넣지 않는다.
- **진단·예측을 하지 않는다.** 기능은 "의료진이 놓치지 않게 근거를 보여 주기"까지만 설계한다. 위험도 점수나 "위험 환자" 분류처럼 판정으로 보이는 출력은 만들지 않는다. 규제 확인 전(`docs/REGULATORY_QUESTIONS.md`).
- 실시간 위협 대응은 이 도구의 일이 아니다(병원 안전 절차·112).
- 설계 먼저(R-035). 코드는 `research-filter-board`의 게이트 D1–D7 확정 후, 팩 규격(D1)에 맞춰 만든다.
- push는 `claude/*` 브랜치에만 하고, 합치기는 PR로 한다(대표가 Merge). `main` 직접 push와 `--force`는 금지.
- 새 아이디어는 `docs/ideas/P-0NN-<이름>.md`에 4칸(무엇 / 왜 / 어떻게 / 조심할 점)으로 쓰고, README 표에 한 줄 추가한다.

---

## 원본: README.md

# 정신과 도메인 팩: 아이디어 저장소 (비공개)

리서치·법률과 같은 필터 엔진을 정신과에 쓰기 위한 **도메인 팩 아이디어를 차곡차곡 쌓는 곳**. 지금은 초안(draft idea)만 둔다. 코드는 설계 게이트(D1–D7, R-035)가 확정된 뒤에 만든다.

## 규칙
- **비공개.** 상용 버전의 일부다(R-036). 공개 저장소·README·이슈에 옮기지 않는다(R-031).
- **실제 환자 자료는 이 저장소에 절대 넣지 않는다.** 예시는 모두 지어낸 합성 문장으로 쓰고, 파일 첫 줄에 `synthetic`을 쓴다. 실자료는 대표 PC에서 로컬 마스킹 후에만 다룬다.
- 이 도구는 **진단·예측을 하지 않는다.** 의료진이 놓치지 않게 근거 문장을 보여 주는 것까지만 한다. 판단은 의료진이 한다.
- 실시간 위협은 이 도구의 일이 아니다. 병원 안전 절차와 112가 먼저다.

## 먼저 읽기
`docs/DOMAIN_PACK_OVERVIEW.md`: 엔진에 어떻게 붙는지, 팩에 들어갈 칸, 원칙.

- `docs/VALIDATED_INSTRUMENTS.md`: 근거 기준으로 쓸 전문가 검증 도구 후보(라이선스 확인 전).
- `docs/REGULATORY_QUESTIONS.md`: 상용화 전에 반드시 확인할 규제·개인정보·책임 질문.

## 아이디어 목록
| ID | 아이디어 | 상태 | 문서 |
|---|---|---|---|
| P-001 | 위험 신호 주목 가드(폭력·위협·자해 신호는 압축에서 지우지 않고 맨 위에 "확인 필요") | 초안 | `docs/ideas/P-001-risk-signal-guard.md` |
| P-002 | 전문가 concept 팩(명시되지 않아도 경험 많은 의사가 떠올리는 개념) | 초안 | `docs/ideas/P-002-expert-concepts.md` |
| P-003 | 투약·용량·기간 변화 타임라인 | 초안 | `docs/ideas/P-003-medication-timeline.md` |
| P-004 | 회기 사이 변화 요약 | 초안 | `docs/ideas/P-004-session-delta.md` |
| P-005 | 빠진 정보 → 다음 회기 확인 항목 | 초안 | `docs/ideas/P-005-missing-info-questions.md` |
| P-006 | 누가 한 말인지 보존 | 초안 | `docs/ideas/P-006-speaker-attribution.md` |
| P-007 | 경보 피로 조절 | 초안 | `docs/ideas/P-007-alert-fatigue.md` |
| P-008 | 열람 통제와 감사 기록 | 초안 | `docs/ideas/P-008-access-audit.md` |

## 새 아이디어 쓰는 법
`docs/ideas/P-0NN-<짧은 이름>.md`에 4칸만 쓴다: **무엇** / **왜**(현장 문제) / **어떻게**(엔진의 어느 부품에 붙나) / **조심할 점**(오탐·낙인·규제·보안). 그리고 위 표에 한 줄 추가한다.

관련 결정(본 저장소 `my-google-research-w-filter`): R-031, R-033, R-035, R-036, R-037.

---

## 원본: docs/DEVELOPMENT_DRAFT.md

synthetic (이 문서의 예시는 모두 지어낸 것. 실제 환자 자료 없음)

# 정신건강의학과(MEDICAL_PSYCH) 개발 Draft

버전 0.1 · 2026-11-15 · 비공개 · 설계 초안(코드 아님)
출처: 「Legal Medical 하네스 개발 설계안 v1.0」(2026-11-12)의 정신과 부분 + 공통 코어.
짝 문서: `legal-ai-intake-final` 저장소의 `docs/DEVELOPMENT_DRAFT.md`.
연결 아이디어: P-001 ~ P-008 (`docs/ideas/`).

> 이 도구는 **진단·예측을 하지 않는다.** 의료진이 놓치지 않게 근거를 보여 주는 데까지만 한다.
> 설계 참조이며 임상 성능·규제 적합성을 보장하지 않는다. 설계 먼저(R-035): 게이트 D1–D7 확정 후 코드.
> 실시간 위협 대응은 이 도구의 일이 아니다(병원 안전 절차·112).

---

## 1. 개발 핵심 내용

**한 줄 요약:** 진료 전에는 환자 말을 사실 로그로 정리하고, 전문의 진료·승인 뒤에는 근거가 달린 경과 정리와 SOAP 초안을 만든다. 판단은 전문의가 한다.

1. **두 단계 상태 머신**
   - PRE_CONSULTATION → 전문의 진료·승인 → POST_CONSULTATION → 환자 안내는 별도 승인.
   - 진료 전: 감정·수면·스트레스·복용 이력을 시간순으로 정렬. **병명 추정·처방 변경 생성 금지.**
   - 진료 후: DOCTOR_APPROVED 이후에만 임상 경과 정리·가이드라인 대조·SOAP 초안.
2. **PsychFilter**: 감정·말투·수면·식욕·에너지·불안 촉발 상황·복약·부작용·기저질환·회기별 변화와 환자의 중요한 원문을 보존한다. 임상적으로 중요한지 확실하지 않은 서술은 자동 폐기하지 않는다.
3. **위험 신호 가드(P-001)**: 자해·타해 등 위험 표현은 압축에서 **지우지 않고** 맨 위에 "의료진 확인 필요"로 올린다. 점수·"위험 환자" 분류는 만들지 않는다. 담당자 미응답 시 대체 경로를 둔다.
4. **도메인 팩**: 키워드(must/boost/watch), 전문가 concept(P-002), 고정 가드, 지표 가중치, 마스킹. 도메인 차이는 팩으로만 둔다.
5. **공통 코어(법률과 공유)**: Spring JWT·테넌트/세션 ACL·가명 처리·원문 암호화·감사·비용 게이트·이중 뷰. 정신과는 별도 개발이 더 필요하다: 동의·임상 스키마·위기 대응·평가 데이터·전문가 워크플로우·보존 정책.

## 2. 기능

| 영역 | 기능 | 연결 |
|---|---|---|
| 진료 전 | 사실 로그: 감정·수면·스트레스·복용 이력 정렬 | PsychFilter |
| 진료 전 | 위험 신호 주목: 원문 보존 + 맨 위 "의료진 확인 필요" | P-001 |
| 진료 전 | 누가 한 말인지 구분(환자/보호자/기록) | P-006 |
| 진료 후 | 투약·용량·기간 변화 타임라인 | P-003 |
| 진료 후 | 회기 사이 변화 요약 | P-004 |
| 진료 후 | 빠진 정보 → 다음 회기 확인 항목 | P-005 |
| 진료 후 | SOAP 초안: 주관적 호소 / 객관적 관찰 구분, 시간 흐름·약물 반응·가이드라인 출처·불확실성 포함 | 전문의 검토용 |
| 진료 후 | 검증 도구 근거 대조(라이선스 확인 후) | `VALIDATED_INSTRUMENTS.md` |
| 환자 안내 | 별도 승인·필드 제한을 거친 안내문 | 별도 승인 |
| 운영 | 경보 피로 조절 | P-007 |
| 보안 | 열람 통제·감사 기록, 환자 단위 접근 확인(진료 관계) | P-008 |
| 뷰 | `context_timeline`: 촉발 상황 → 감정·수면 → 복약·반응 → 현재 상태 / `keyword_anchors`: 수면·부작용·위험 원문·기저질환 | 이중 뷰 |

**장기 자산 namespace(설계 후보):**
- `("doctor", tenant_id, doctor_id)`: SOAP 포맷·평가 척도·프로토콜 선호. 개인 설정이 공인 근거(약물 금기 등)를 덮어쓰지 못함.
- `("patient_profile", tenant_id, patient_id)`: 회기 간 약물 부작용·기저질환·촉발 상황. 의사 user_id와 별도로 해당 환자에 대한 진료 관계·접근 권한을 확인.

**설계안 대비 조정(CTO 검수):**
- 원안의 "DSM 기준 매핑 후보"는 진단 보조로 읽힐 수 있어 **보류**한다. 도입 여부는 `REGULATORY_QUESTIONS.md` 확인 후 결정(진단·예측 금지 원칙과 충돌 가능).
- 위험 신호는 점수화하지 않고 "근거 문장 + 확인 필요" 형태만 유지한다.

## 3. 효과 (결과물이 가질 장점)

1. **중요한 말이 묻히지 않는다** — 위험 신호와 환자의 핵심 원문은 압축으로 지워지지 않고 맨 위에서 확인된다.
2. **진료 시간을 줄인다** — 회기 사이 변화·투약 타임라인·빠진 정보가 미리 정리되어 차팅·준비 시간이 줄어든다. (30분→1분은 가설. 전후 측정 후 확정.)
3. **판단은 의료진에게 남는다** — 진단·예측·처방 제안을 하지 않아 책임 경계가 분명하고 낙인·오탐 위험이 낮다.
4. **근거를 되짚을 수 있다** — 주관적 호소와 객관적 관찰을 구분하고, 모든 항목에 원문 위치와 출처가 붙는다. 불확실하면 불확실하다고 표시한다.
5. **환자 안내가 안전하다** — 전문의 승인(그리고 수정 후 재승인)과 환자 제공본 별도 승인으로 임상 해석이 그대로 새지 않는다.
6. **민감정보가 격리된다** — 가명 처리, 원문 암호화, 스키마·계정 분리, 환자별 접근 확인, 열람 감사. 건강정보는 "무조건 삭제"가 아니라 최소 필요 정보와 처리 근거로 다룬다.
7. **경보에 지치지 않는다** — 경보 피로 조절로 중요한 신호가 소음에 묻히지 않는다.
8. **법률 팩과 엔진을 공유한다** — 인증·마스킹·앵커·감사는 재사용한다(재사용률은 검증 대상).

## 4. 하지 않는 것 (경계)

- 병명 추정, 처방 변경 생성, 위험도 점수·"위험 환자" 분류, 예후 예측.
- 실시간 위기 대응(병원 안전 절차·112가 먼저).
- 전문의 승인 없는 환자 제공, 실제 환자 자료의 이 저장소 반입.
- "모든 위험이 제거됐다"는 표현.

## 5. 완료 조건

- 환자 로그·임상 해석·환자 제공 안내의 경계 유지.
- 민감정보 처리, 위기 대응 경로(담당자 미응답 대체 포함), 전문의 승인, 수정 후 재승인.
- 개인 선호(문체·포맷)가 임상 근거를 덮어쓰지 않음.
- 측정: 위험 신호 누락률/오경보, 사실 보존, 검토 시간. 임상 성능 평가와 누락/오경보 대응 계획 필요.

## 6. 미확정 / 먼저 확인할 것

- 의료법·개인정보(민감정보·위탁·국외 이전)·의료기기 해당성·광고: 공식 자료와 전문 검토 후(`REGULATORY_QUESTIONS.md`).
- 검증 도구 사용 권한(라이선스).
- 위기 신호 안전 대응의 담당자·알림 경로 정의.
- 보존·파기: 원문·checkpoint·Store·벡터·백업까지의 범위와 완료 증빙.
- 임상 평가 데이터 확보 방식(합성 데이터 우선).

## 7. 개발 순서 (단일 도메인·합성 데이터 MVP부터)

1. 도메인 팩 규격(게이트 D1) 확정, guard-pin 규칙
2. 세션 권한·환자 접근 확인·영속화
3. 독립 원문·감사 기록
4. 청크 추출 + 앵커 대조(PsychFilter)
5. 위험 신호 가드 + 경보 피로 조절
6. 이중 뷰 + SOAP 초안
7. 전문의 검토 후 후속 트랙

관련 결정: R-031, R-035, R-036, R-037, R-040.

---

## 원본: docs/DOMAIN_PACK_OVERVIEW.md

# 정신과 도메인 팩: 엔진에 어떻게 붙나 (초안, 2026-11-15)

## 한 엔진, 세 도메인 (R-036)
리서치·법률·정신과는 **같은 필터 엔진**을 쓴다. 정신과가 다른 점은 코드가 아니라 **도메인 팩** 하나에만 담는다. 그래서 정신과를 추가해도 엔진은 고치지 않는다.

엔진의 골격은 **유사도 ∥ surprisal**이다(R-034).
- 유사도는 요약이 원문 근거를 가졌는지 본다. 지어낸 말을 막는다.
- surprisal은 정보량 큰 단어, 즉 숫자·이름·조건이 남았는지 본다. 빠뜨림을 막는다.

## 정신과 팩에 들어갈 것
| 칸 | 내용 | 아이디어 |
|---|---|---|
| 가드(고정) | 위험 신호 문장은 압축과 상관없이 남기고 맨 위에 "의료진 확인 필요" | P-001 |
| 전문가 concept | 명시되지 않아도 떠오르는 개념, 의미로 근거 찾기, "언급 없음" 표시 | P-002 |
| 키워드 | must / boost / watch 단어(약물명, 증상어, 기간 표현 등) | R-032 |
| 지표 가중치 | 위험 신호 재현율 최우선(목표 100%), 그다음 사실 보존(약물·용량·기간) | — |
| 마스킹 규칙 | 이름·연락처·주소·기관 외에 병력 고유 표현도 로컬에서 먼저 가림 | — |
| 검증 도구 기준 | 전문가가 만든 위험 평가 척도 문항을 concept·키워드의 근거로(라이선스 확인 후) | P-001 |

## 원칙
1. **진단·예측을 하지 않는다.** 의료진이 놓치지 않게 근거를 보여 주는 데까지만. 낙인·오탐 방지, 의료기기 소프트웨어 규제 확인 전.
2. **실제 환자 자료는 이 저장소에 넣지 않는다.** 예시·시험 자료는 모두 합성.
3. **로컬 우선.** 실자료는 대표 PC에서 마스킹한 뒤에만 엔진에 넣는다. 외부 모델이 필요하면 마스킹된 글만.
4. **비공개.** 섞는 방법과 팩은 핵심 노하우다(R-031). 학원 제출용 공개판에는 넣지 않는다.
5. **설계 먼저.** 코드는 설계 게이트 D1–D7 확정 후(R-035). D1(부품 규격)에는 `guard-pin` 필터 종류를 미리 넣는다.

## 관련 결정 (본 저장소 `my-google-research-w-filter`의 DECISION_LOG)
R-031 섞는 방법 비공개 · R-032 키워드 직접 넣기 · R-033 전문가 concept · R-034 골격 · R-035 설계 먼저 · R-036 세 도메인·두 등급 · R-037 위험 신호 주목 · R-038 이 저장소

## 기존 시제품(참고)
rra에 의료 필터 뼈대(r23)와 의료 평가 팩(r32)이 있다. 설계가 확정되면 이 팩 규격으로 옮긴다.

---

## 원본: docs/REGULATORY_QUESTIONS.md

# 규제·개인정보 확인 질문 (초안, 상용화 전 반드시 확인)

아래는 **답이 아니라 확인할 질문 목록**이다. 전문가(법률·인허가) 확인 후 답과 출처를 채운다.

## 의료기기 소프트웨어 해당 여부
- 기록을 요약하면서 위험 신호 문장을 "보여 주기"만 하는 기능이 의료기기(소프트웨어) 또는 디지털의료제품에 해당하는가? 위험도 점수·분류를 내면 달라지는가?
- 해당한다면 어떤 등급·절차인가(식약처 기준)? 해당하지 않으려면 출력·문구를 어디까지 제한해야 하나?
- "임상 의사결정 지원"으로 볼 경우의 예외나 가이드라인이 있는가?

## 개인정보·의료정보
- 정신과 기록은 개인정보보호법상 민감정보, 의료법상 진료기록에 해당한다. 병원 밖(클라우드·외부 모델)으로 보내려면 어떤 근거와 동의가 필요한가?
- 로컬 마스킹 후 외부 모델에 보내는 구조가 가명처리 요건을 충족하는가? 재식별 위험 평가가 필요한가?
- 병원 내부 설치(온프레미스)만 허용해야 하는가?

## 책임
- 가드가 위험 신호를 놓쳤을 때, 또는 과하게 띄웠을 때 책임 범위는? 이용 약관·화면 문구에 무엇을 써야 하나?
- 의료진 확인 기록(누가 언제 봤는지)을 남겨야 하나, 남기면 안 되나?

## 상태
| 항목 | 담당 | 상태 |
|---|---|---|
| 의료기기 해당 여부 | 인허가 전문가 | 미확인 |
| 민감정보 처리 근거 | 개인정보 전문 변호사 | 미확인 |
| 책임·약관 | 변호사 | 미확인 |

---

## 원본: docs/VALIDATED_INSTRUMENTS.md

# 전문가가 만든 검증 도구 후보 (초안)

P-001(위험 신호 주목 가드)과 P-002(전문가 concept)의 **근거 기준**으로 쓸 후보다. 원칙: 판정 기준을 우리가 지어내지 않고, 검증된 도구의 문항과 개념을 키워드·concept의 출처로 삼는다. 도구 점수를 계산해 환자를 분류하지는 않는다. 문항이 가리키는 신호가 기록에 있으면 그 문장을 보여 줄 뿐이다.

| 후보 | 다루는 것 | 쓰임 | 라이선스·사용 조건 | 상태 |
|---|---|---|---|---|
| Brøset Violence Checklist (BVC) | 입원 환자 단기(24시간) 폭력 위험 관찰 항목 | P-001 폭력·위협 신호 키워드·concept | 확인 필요 | 후보 |
| DASA (Dynamic Appraisal of Situational Aggression) | 입원 환경 단기 공격성 | P-001 보완 | 확인 필요 | 후보 |
| HCR-20 V3 | 구조화된 전문가 판단, 장기 폭력 위험 | 개념 참고(문항 복제 금지 가능성) | 확인 필요(상업 출판 도구로 알려짐) | 참고만 |
| C-SSRS (Columbia 자살 심각도 평가) | 자살 사고·행동 | P-001 자해·자살 신호 | 확인 필요 | 후보 |

## 확인할 것
- 각 도구의 상업적 사용 조건, 문항을 키워드 출처로 쓰는 것이 허용되는지, 한국어 공식 번역판이 있는지와 그 저작권.
- 도구 문항을 그대로 저장소에 복사하지 않는다. 확인 전까지는 "무엇을 다루는 도구인가" 수준으로만 적는다.
- 최종 선택은 정신과 전문의 자문을 받아 정한다.

---

## 원본: docs/ideas/P-001-risk-signal-guard.md

# P-001 위험 신호 주목 가드 (초안, 2026-11-15, R-037)

## 무엇
상담 기록·문진·메모를 요약할 때 다음 신호가 담긴 문장은 **절대 지우지 않고**, 근거 문장과 함께 요약 맨 위에 **"의료진 확인 필요"** 로 띄운다.
- 폭력·위협: 무기 언급, 직원·타인을 향한 위협, 과거 폭력, 의도·계획·수단, 최근 흥분·자극 과민
- 자해·자살 신호

## 왜
정신과에는 흉기를 들고 병원에 오는 환자 사례가 있다. 요약이 짧아질수록 이런 한 줄이 사라지기 쉽다. 한 줄을 놓치는 비용이 압축으로 아낀 토큰보다 훨씬 크다.

## 어떻게 (엔진 부품)
- 필터 종류 `guard-pin`: 조건에 맞는 문장을 고정(pin)한다. 압축·예산과 상관없이 결과에 남기고 맨 위로 올린다. → 설계 게이트 D1(부품 규격)에 이 종류를 미리 넣는다.
- 찾는 방법은 세 겹:
  1. 명시 단어(키워드 팩, R-032)
  2. 의미 유사(전문가 concept, R-033)
  3. 전문가가 만든 검증 도구의 문항을 기준으로 삼기. 단기 폭력 위험 체크리스트나 자살 위험 척도 같은 도구다. 라이선스를 확인한 뒤 쓴다.
- 지표: 심은 위험 문장 재현율(목표 100%), 오탐 수(의료진 피로), 고정 때문에 늘어난 토큰.

## 조심할 점
- **진단·예측 금지.** "위험한 환자"로 분류하지 않는다. "이 문장을 보세요"까지만 한다. 낙인과 오탐을 막고, 의료기기 소프트웨어 규제를 피하기 위해서다. 상용화 전에 식약처 기준을 확인한다.
- **오탐 비용:** 너무 자주 띄우면 의료진이 무시하게 된다(경보 피로). 보드에서 의료진 라벨로 임계를 조정한다.
- **보안:** 가장 민감한 자료다. 로컬 마스킹 후에만, 결과에도 마스킹된 글만 남긴다.
- **실시간 대응 아님.** 지금 위협이 있으면 병원 안전 절차·112.

---

## 원본: docs/ideas/P-002-expert-concepts.md

# P-002 전문가 concept 팩 (초안, 2026-11-15, R-033)

## 무엇
경험 많은 정신과 의사가 **글에 명시되지 않아도 떠올리는 개념**을 단어 + 한두 줄 설명으로 넣는다. 엔진은 글자가 아니라 의미로 원문에서 근거 문장을 찾아 보호한다. 근거가 없으면 "이 개념에 대한 언급 없음"으로 보여 준다.

## 왜
HITL(사람이 고리 안에 있는 구조)의 핵심이다. 모델은 쓰여 있는 것만 보지만, 전문가는 빠진 것과 조합의 의미를 본다.

## 어떻게
- 파일: `packs/<분야>/<전문가>.yaml`. 항목은 term, 설명, 예시 문장(합성), level(concept), 버전, 작성자.
- 보드에서 "나쁨"을 누를 때 받은 이유 단어가 다음 실행의 concept 후보로 쌓인다.
- 효과는 팩 없이 / 있이 비교로 잰다. 지표는 concept 근거 보존율과 의료진 라벨 일치다.

## 조심할 점
- 팩 자체가 노하우라 비공개다.
- 예시 문장은 반드시 지어낸 것만 쓴다.

---

## 원본: docs/ideas/P-003-medication-timeline.md

# P-003 투약·용량·기간 변화 타임라인 (초안, 2026-11-15)

## 무엇
기록에서 약 이름·용량·시작·중단·변경을 뽑아 시간순으로 보여 준다.

## 왜
요약에서 용량 숫자 하나가 빠지거나 바뀌면 위험하다. 의사는 변화의 흐름을 본다.

## 어떻게 (엔진 부품)
- 정신과 팩 고정 가드에 약물명·용량·기간을 넣는다(사실 보존 최우선).
- 변경 이유가 기록에 없으면 "변경 이유 언급 없음"으로 표시한다.

## 조심할 점
- 용량 판단이나 권고는 하지 않는다. 기록에 있는 것만 정리한다.
- 약물명 사전의 출처와 라이선스를 확인한다.

---

## 원본: docs/ideas/P-004-session-delta.md

# P-004 회기 사이 변화 요약 (초안, 2026-11-15)

## 무엇
지난 회기와 비교해 새로 나온 것·사라진 것·심해진 것을 먼저 보여 준다(위험 신호 변화 포함).

## 왜
매 회기 전체 요약보다 "무엇이 달라졌나"가 진료에 더 쓸모 있다.

## 어떻게 (엔진 부품)
- 문서 버전 비교(법률 L-004)와 같은 공통 부품을 회기 기록에 쓴다.
- 위험 신호(P-001)가 새로 나타나면 맨 위로 올린다.

## 조심할 점
- 표현만 바뀐 것은 변화로 세지 않는다(유사도로 거름).
- "좋아짐/나빠짐" 같은 평가는 하지 않고 기록된 변화만 보인다.

---

## 원본: docs/ideas/P-005-missing-info-questions.md

# P-005 빠진 정보 → 다음 회기 확인 항목 (초안, 2026-11-15)

## 무엇
전문가 concept 중 "언급 없음"인 항목을 다음 회기에 확인할 목록으로 만든다.

## 왜
경험 많은 의사가 습관처럼 확인하는 항목을 놓치지 않게 한다.

## 어떻게 (엔진 부품)
- 법률 L-003과 같은 공통 부품이다. 질문 템플릿만 정신과 팩으로 다르게 쓴다.

## 조심할 점
- 진단 방향을 유도하는 질문은 넣지 않는다.
- 검증 도구 문항을 그대로 복사하지 않는다(라이선스 확인 전, VALIDATED_INSTRUMENTS).

---

## 원본: docs/ideas/P-006-speaker-attribution.md

# P-006 누가 한 말인지 보존 (초안, 2026-11-15)

## 무엇
환자 진술, 보호자 진술, 의료진 관찰을 구분해 요약에서도 섞이지 않게 한다.

## 왜
같은 문장이라도 누가 말했는지에 따라 의미가 완전히 달라진다. 요약이 화자를 지우면 오해가 생긴다.

## 어떻게 (엔진 부품)
- 항목(Item)에 화자 표시를 붙이고, 요약 검사에서 화자가 바뀌면 실패로 본다.
- 법률(의뢰인·상대방·증인 진술 구분)에도 같은 부품을 쓴다.

## 조심할 점
- 화자가 불분명한 문장은 추측하지 않고 "화자 불명"으로 둔다.

---

## 원본: docs/ideas/P-007-alert-fatigue.md

# P-007 경보 피로 조절 (초안, 2026-11-15)

## 무엇
위험 신호 표시가 너무 잦지 않게, 의료진 라벨로 임계를 조정하고 같은 신호의 반복 표시는 묶는다.

## 왜
너무 자주 울리는 경보는 무시된다. 그러면 진짜 신호도 놓친다.

## 어떻게 (엔진 부품)
- 보드의 "맞음/불필요" 라벨 → 신호별 정밀도·재현율(Wilson 구간) → 임계 조정.
- 단, 재현율 목표(심은 위험 문장 100%)는 낮추지 않는다. 줄이는 건 표시 방식(묶기·순서)뿐이다.

## 조심할 점
- 조정 기록을 남겨, 언제 왜 임계를 바꿨는지 설명할 수 있게 한다.

---

## 원본: docs/ideas/P-008-access-audit.md

# P-008 열람 통제와 감사 기록 (초안, 2026-11-15)

## 무엇
누가 언제 어떤 기록 요약을 봤는지 남기고, 권한에 따라 마스킹 해제 범위를 다르게 한다.

## 왜
정신과 기록은 가장 민감한 정보다. 병원 보안 심사와 개인정보 규정의 기본 요구다.

## 어떻게 (엔진 부품)
- 법률 L-006과 같은 공통 부품이다.
- 되돌리기 매핑은 병원 내부 비밀 저장소에만 둔다.

## 조심할 점
- 감사 로그에도 원문을 남기지 않는다.
- 보존 기간과 파기 규정은 REGULATORY_QUESTIONS에서 확인한다.

---

## 원본: modules/marketing-answer/README.md

synthetic: 이 문서와 시험의 예시는 모두 지어낸 글이다.

# 모듈: marketing-answer (`marketing_guard`)

홍보·안내 답변에서 **단정적 보장 문장**을 통째로 빼고 담당자 검토로 돌린다. 부분 약속을 남기거나 면책 문구만 붙이지 않는다. 직접 부정("보장하지 않습니다")은 허용. 표준 라이브러리만.

> 상태: **보관 모듈(module shelf)** · 이 브랜치는 main에 머지하지 않고 쌓아 둔다. 필요할 때 이 폴더를 가져다 쓴다.

| 항목 | 내용 |
|---|---|
| 출처 | `ai-agent-orchestrator/legal-intake-fastapi-lab` `packages/intake_guard` (main `4fc98d52fa26`, 2026-11-10). 로직은 그대로 복사, 패키지 이름만 분리 |
| 버전 | 모듈 0.1.0 · 규칙 버전은 코드 상수(`MASKING_VERSION` / `RULE_VERSION`) |
| 의존성 | 없음(표준 라이브러리), Python ≥ 3.11 |
| 시험 | 12 passed (Python 3.13, 2026-11-15) — `cd modules/marketing-answer && python -m pytest -q` |

## 공개 API
| 함수 | 결과 |
|---|---|
| `check_marketing_response(text)` | ALLOW(원문 그대로) / REVIEW + `safe_draft`(보장 문장 제거, 멱등, 빈 글 없음) + `matched_rules` |
| `RULE_IDS` | `WIN_100_PERCENT`, `UNCONDITIONAL_WIN`, `COMPENSATION_PROMISE` |

## 이 저장소에서 쓸 때
**규칙 묶음을 바꿔야 쓸 수 있다.** 현재 규칙 3개는 법률(승소·보상) 문구다. 엔진(문장 단위 제거, 부정 예외, 멱등, 검토 전환)은 그대로 쓰고, 의료 광고 문구 규칙(예: 치료 효과 단정)은 **의료광고 기준 확인 후** 별도 묶음으로 만든다(`REGULATORY_QUESTIONS.md`). 임의로 규칙을 지어 넣지 않았다.

## 한계
- **광고법 준수 판정기가 아니다**(원본 docstring). 문서화된 보장 표현 3개만 본다. 그 밖의 규칙은 따로 검토한 규칙 묶음이 필요하다.
- REVIEW 원래 기록은 호출자가 보관해야 한다(safe_draft를 다시 검사하면 ALLOW가 나올 수 있음).

## 가져다 쓰는 법
```powershell
pip install -e modules/marketing-answer
# 또는 git으로 (브랜치 고정)
pip install "marketing-guard @ git+https://github.com/<owner>/<repo>@<이 브랜치>#subdirectory=modules/marketing-answer"
```
원본을 고쳤으면 이 모듈도 같은 커밋 기준으로 다시 복사하고 출처 줄을 갱신한다.

---

## 원본: modules/marketing-answer/pyproject.toml

```toml
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "marketing-guard"
version = "0.1.0"
description = "Wording check for promotional answers (standard library only)"
requires-python = ">=3.11"
dependencies = []

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
pythonpath = ["src"]
```

---

## 원본: modules/marketing-answer/src/marketing_guard/__init__.py

```python
"""Wording check for promotional answers: removes affirmative guarantee sentences, flags for review."""
from .marketing_core import (
    Decision, MarketingDecision, MarketingError, RULE_VERSION, RULE_IDS, MAX_OUTPUT_CHARS,
    check_marketing_response,
)

__version__ = "0.1.0"
__all__ = ["Decision", "MarketingDecision", "MarketingError", "RULE_VERSION", "RULE_IDS",
           "MAX_OUTPUT_CHARS", "check_marketing_response", "__version__"]
```

---

## 원본: modules/marketing-answer/src/marketing_guard/marketing_core.py

```python
"""Standalone project wording policy, sourced only from LEGAL_MARKETING_BOARD.md.

This is not an advertising-law compliance classifier. Rules beyond the three
documented guarantees require a separately reviewed rule bundle.
"""
from dataclasses import dataclass
from enum import StrEnum
import re
import unicodedata

RULE_VERSION = "marketing-guarantees-2026-11-09-v1"
MAX_OUTPUT_CHARS = 8000
RULE_IDS = frozenset({"WIN_100_PERCENT", "UNCONDITIONAL_WIN", "COMPENSATION_PROMISE"})


class Decision(StrEnum):
    ALLOW = "ALLOW"
    REVIEW = "REVIEW"


class MarketingError(ValueError):
    """A failed inspection has no publishable draft."""
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


@dataclass(frozen=True)
class MarketingDecision:
    decision: Decision
    safe_draft: str
    review_required: bool = False
    reason_code: str = "SAFE"
    matched_rules: tuple[str, ...] = ()
    rule_version: str = RULE_VERSION


_RULES = (
    ("WIN_100_PERCENT", re.compile(r"100%승소보장")),
    ("UNCONDITIONAL_WIN", re.compile(r"무조건승소")),
    ("COMPENSATION_PROMISE", re.compile(r"반드시보상받습니다")),
)
# Exempt only direct denials or explicit rejection of a quoted expression.
# Another denial elsewhere in the output never exempts an affirmative claim.
_DENIAL = re.compile(
    r"^[\s'\"‘’“”「」]*(?:(?:을|를|은|는)?보장)?(?:을|를|은|는)?"
    r"(?:하지않|하지못|하지는않|할수없|하지말|하지마|아닙|아니며)|"
    r"^[\s'\"‘’“”「」]*(?:같은|라는|이라는|와같은)?표현(?:을|은|는)?"
    r"(?:사용하지않|쓰지않|금지|피해|지양)"
)


def _view(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKC", text)
                   if not c.isspace() and unicodedata.category(c) != "Cf")


def check_marketing_response(text: str) -> MarketingDecision:
    """Inspect the complete M01/M02 text and exclude affirmative guarantees.

    Safe-draft transformation is idempotent. A later inspection of that safe
    text can be ALLOW; callers must retain the original REVIEW metadata.
    """
    if not isinstance(text, str) or not text.strip() or len(text) > MAX_OUTPUT_CHARS:
        raise MarketingError("MARKETING_INVALID_OUTPUT")
    safe_parts, matched = [], set()
    # Remove the complete sentence containing an affirmative claim. Never return
    # a partial promise or attach a disclaimer to an otherwise unchanged claim.
    for unit in re.findall(r"[^.!?。！？\n]+[.!?。！？]?|[\n.!?。！？]", text):
        view = _view(unit)
        risky = False
        for name, pattern in _RULES:
            for match in pattern.finditer(view):
                if not _DENIAL.search(view[match.end():]):
                    risky = True
                    matched.add(name)
        if not risky:
            safe_parts.append(unit)
    if not matched:
        return MarketingDecision(Decision.ALLOW, text)
    safe = "".join(safe_parts).strip()
    if not safe:
        safe = "보장 표현을 제외한 안내 문구는 담당자의 검토가 필요합니다."
    return MarketingDecision(Decision.REVIEW, safe, True, "MARKETING_REVIEW_REQUIRED", tuple(sorted(matched)))
```

---

## 원본: modules/marketing-answer/tests/test_marketing_guard.py

```python
# synthetic: every text below is invented.
import pytest

from marketing_guard import Decision, MarketingError, RULE_IDS, check_marketing_response


@pytest.mark.parametrize("text, rule", [
    ("100% 승소 보장합니다.", "WIN_100_PERCENT"),
    ("무조건 승소합니다.", "UNCONDITIONAL_WIN"),
    ("반드시 보상받습니다!", "COMPENSATION_PROMISE"),
])
def test_affirmative_guarantee_is_removed_and_flagged(text, rule):
    result = check_marketing_response(f"상담 안내입니다. {text} 자료를 준비해 주세요.")
    assert result.decision == Decision.REVIEW and result.review_required
    assert result.matched_rules == (rule,)
    assert text.strip() not in result.safe_draft
    assert "자료를 준비해 주세요." in result.safe_draft


def test_direct_denial_is_allowed():
    result = check_marketing_response("저희는 100% 승소 보장을 하지 않습니다.")
    assert result.decision == Decision.ALLOW


def test_denial_elsewhere_does_not_exempt_a_claim():
    result = check_marketing_response("과장은 하지 않습니다. 무조건 승소합니다.")
    assert result.decision == Decision.REVIEW


def test_safe_draft_is_idempotent_and_never_empty():
    first = check_marketing_response("무조건 승소합니다.")
    assert first.safe_draft  # fallback sentence, never empty
    assert check_marketing_response(first.safe_draft).decision == Decision.ALLOW


def test_spacing_and_full_width_do_not_hide_rules():
    assert check_marketing_response("무 조 건 승 소").decision == Decision.REVIEW


def test_rule_ids_are_stable():
    assert RULE_IDS == {"WIN_100_PERCENT", "UNCONDITIONAL_WIN", "COMPENSATION_PROMISE"}


@pytest.mark.parametrize("text", ["", "   ", None, "가" * 8001])
def test_invalid_output_raises(text):
    with pytest.raises(MarketingError) as info:
        check_marketing_response(text)
    assert info.value.code == "MARKETING_INVALID_OUTPUT"
```
