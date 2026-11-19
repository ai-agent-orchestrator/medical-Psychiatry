synthetic

# 브랜치 스냅샷: claude/module-masking-unified

- 원격: `origin/claude/module-masking-unified`
- 커밋: `d36b7e1c07cb8019415504fe0aed776d70fcfcec`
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
- `modules/masking-unified/README.md`
- `modules/masking-unified/pyproject.toml`
- `modules/masking-unified/src/pii_mask/__init__.py`
- `modules/masking-unified/src/pii_mask/core.py`
- `modules/masking-unified/src/pii_mask/dpapi.py`
- `modules/masking-unified/tests/test_pii_mask.py`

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

## 원본: modules/masking-unified/README.md

synthetic: 이 문서와 시험의 예시는 모두 지어낸 글이다.

# 모듈: masking-unified (`pii_mask`)

정본 `redact.py`(R-007)의 한국어 식별자 탐지 + `nc_guard`의 비밀값 탐지 + legal-intake의 "정규화해서 찾고 원문 좌표에서 바꾸기"를 **하나로 합친** 마스킹. 표준 라이브러리만.

> 상태: **보관 모듈(module shelf)** · 이 브랜치는 main에 머지하지 않고 쌓아 둔다. 필요할 때 이 폴더를 가져다 쓴다.

| 항목 | 내용 |
|---|---|
| 출처 | `nightcoder-v2` `redact.py`·`nc_guard.py`(main) + `legal-intake-fastapi-lab` `policy_core.mask_personal_data` @ `4fc98d52fa26`. 패턴·제외 규칙은 복사, 합치는 코드는 새로 씀(2026-11-15) |
| 버전 | 모듈 0.1.0 |
| 의존성 | 없음(표준 라이브러리), Python ≥ 3.11 |
| 시험 | 30 passed, 1 skipped(Windows 전용 DPAPI 왕복) (Python 3.13, 2026-11-15) — `cd modules/masking-unified && python -m pytest -q` |

## 공개 API
| 함수 | 결과 |
|---|---|
| `mask(text, terms=(), mapping=None, style="numbered")` | `MaskResult(text, kinds, count)` · numbered: `[전화1]`(되돌림 가능) / label: `[PHONE]`(legal-intake와 같은 출력, 한 방향) |
| `unmask(text, mapping)` | numbered 토큰 복원. 비밀값은 복원 안 됨 |
| `Mapping` | 메모리 안의 되돌림 표. `repr`에 값 없음 |
| `dpapi.save / load` | Windows DPAPI 암호화 저장(평문 저장 경로 없음, 저장소 안 경로 거부) |

## 이 저장소에서 쓸 때
기본 식별자는 가리지만 **병력·진단명·기관명 같은 의료 고유 표현은 못 잡는다** → 정신과 팩의 마스킹 칸(용어 목록 `terms`)으로 보완. 실제 환자 자료는 대표 PC에서만.

## 한계
- 탐지 9종: 주민번호·이메일·카드·사업자번호·전화·사건번호·주소·차량번호·계좌 + 비밀값 8종. **이름은 `terms`에 넣어야만** 가린다.
- 날짜·금액(`원`, 쉼표 금액)은 식별자로 보지 않는다(redact.py 규칙).
- 규칙 기반이다. 완전한 익명화를 보장하지 않는다.
- `redact.py`와 달리 이름 후보 제안(LLM)·terms 파일 관리·lockdown 연동은 넣지 않았다(호출자 몫).

## 가져다 쓰는 법
```powershell
pip install -e modules/masking-unified
pip install "pii-mask @ git+https://github.com/<owner>/<repo>@<이 브랜치>#subdirectory=modules/masking-unified"
```
원본을 고쳤으면 이 모듈도 같은 커밋 기준으로 다시 복사하고 출처 줄을 갱신한다.

---

## 원본: modules/masking-unified/pyproject.toml

```toml
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "pii-mask"
version = "0.1.0"
description = "Unified local masking for Korean text: credentials, identifiers, user terms; reversible numbered tokens (standard library only)"
requires-python = ">=3.11"
dependencies = []

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
pythonpath = ["src"]
```

---

## 원본: modules/masking-unified/src/pii_mask/__init__.py

```python
"""Unified local masking (redact.py patterns + nc_guard credentials + original-coordinate replacement)."""
from .core import (
    MASKING_VERSION, MaskError, MaskResult, Mapping, PII_PATTERNS, SECRET_PATTERNS,
    contains_pii, mask, unmask,
)

__version__ = "0.1.0"
__all__ = ["MASKING_VERSION", "MaskError", "MaskResult", "Mapping", "PII_PATTERNS", "SECRET_PATTERNS",
           "contains_pii", "mask", "unmask", "__version__"]
```

---

## 원본: modules/masking-unified/src/pii_mask/core.py

```python
"""Unified local masking: one detector set, two output styles, reversible mapping kept in memory.

Sources merged (logic copied, not re-invented):
- nightcoder `redact.py` (R-007 canonical): Korean identifier patterns and their exclusions
  (dates/money are not identifiers), user term list, reversible numbered tokens.
- nightcoder `nc_guard.py`: credential patterns, always one-way.
- legal-intake `policy_core.mask_personal_data`: detect on an NFKC / zero-width-free view,
  replace spans in the ORIGINAL text, never overlap spans.

This is rule-based. It does not guarantee anonymisation; unknown names stay unknown
until they are added to ``terms``.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import re
import unicodedata

MASKING_VERSION = "unified-2026-11-15-v1"
MAX_CHARS = 200_000
TOKEN = re.compile(r"\[[^\[\]\r\n]{1,80}\]")

# One-way credentials (nc_guard.SECRET_PATTERNS). ASSIGNED_SECRET keeps the key name.
SECRET_PATTERNS = (
    ("OPENAI_KEY", re.compile(r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_\-]{20,}")),
    ("ANTHROPIC_KEY", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("GOOGLE_KEY", re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}")),
    ("GITHUB_TOKEN", re.compile(r"\b(?:ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}")),
    ("AWS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("PRIVATE_KEY", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    ("ASSIGNED_SECRET", re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"]([^\s'\"]{8,})['\"]")),
)

# Reversible identifiers, in priority order (earlier kinds win overlaps).
# kind, english label (style="label"), pattern
PII_PATTERNS = (
    ("주민번호", "ID_NUMBER", re.compile(r"(?<!\d)\d{6}[-\s]?[1-8]\d{6}(?!\d)")),
    ("이메일", "EMAIL", re.compile(r"(?<![A-Za-z0-9.+-])[A-Za-z0-9._%+\-]+@[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?"
                                 r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)+")),
    ("카드", "CARD", re.compile(r"(?<!\d)(?:\d{4}[- ]?){3}\d{4}(?!\d)")),
    ("사업자번호", "BUSINESS_ID", re.compile(r"(?<!\d)\d{3}-\d{2}-\d{5}(?!\d)")),
    ("전화", "PHONE", re.compile(r"(?<!\d)(?:\+82[- .]?(?:0?10|0?2|0?[3-6][1-5]|0?70)|"
                                r"0(?:10|11|16|17|18|19|2|[3-6][1-5]|70))[- .]?\d{3,4}[- .]?\d{4}(?!\d)")),
    ("사건번호", "CASE_NO", re.compile(r"(?<!\d)\d{4}\s*([가-힣]{1,3})\s*\d+(?!\d)")),
    ("주소", "ADDRESS", re.compile(
        r"(?<![가-힣])(?:[가-힣]{2,}(?:특별자치도|특별자치시|특별시|광역시|도|시))\s+"
        r"(?:[가-힣0-9]+(?:시|군|구)\s+){1,2}(?:[가-힣0-9]+(?:읍|면)\s+)?"
        r"[가-힣0-9]+(?:로|길|동|리)(?:\s+[가-힣0-9]+(?:길|동|리))?\s*\d+(?:-\d+)?"
        r"(?:\s+\d+(?:동|호)){0,2}")),
    ("차량번호", "VEHICLE", re.compile(r"(?<!\d)\d{2,3}[가-힣]\d{4}(?!\d)")),
    ("계좌", "ACCOUNT", re.compile(r"(?<![\d,])\d{2,6}(?:[- ]\d{2,8}){1,4}(?!\d)|(?<![\d,])\d{10,}(?!\d)")),
)
_NOT_CASE = {"년", "월", "일", "시", "분", "원", "개", "명", "건", "번", "호", "층"}
_MONEY_AFTER = re.compile(r"\s*(?:원|만원|억원|천원|KRW\b|USD\b|달러)")


class MaskError(ValueError):
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


@dataclass
class Mapping:
    """In-memory reversible map. Persist only through an encrypting store (see ``dpapi``)."""
    entries: dict[str, dict[str, str]] = field(default_factory=dict)

    def token_for(self, kind: str, value: str, preferred: str = "") -> str:
        for token, entry in self.entries.items():
            if entry["value"] == value:
                return token
        base = preferred or f"[{kind}1]"
        token, index = base, 2
        while token in self.entries:
            token = (preferred[:-1] + f"_{index}]") if preferred else f"[{kind}{index}]"
            index += 1
        self.entries[token] = {"kind": kind, "value": value}
        return token

    def __repr__(self) -> str:  # never print raw values
        return f"Mapping(<{len(self.entries)} entries>)"


@dataclass(frozen=True)
class MaskResult:
    text: str
    kinds: tuple[str, ...] = ()
    count: int = 0
    version: str = MASKING_VERSION

    @property
    def changed(self) -> bool:
        return self.count > 0


def _view(text: str) -> tuple[str, list[int]]:
    view, positions = [], []
    for offset, char in enumerate(text):
        for normalized in unicodedata.normalize("NFKC", char):
            if unicodedata.category(normalized) != "Cf":
                view.append(normalized)
                positions.append(offset)
    return "".join(view), positions


def _compact(text: str) -> str:
    return re.sub(r"\s+", "", text)


def _protected(text: str) -> list[tuple[int, int]]:
    return [m.span() for m in TOKEN.finditer(text)]


def _overlaps(start, end, spans):
    return any(start < b and end > a for a, b, *_ in spans)


def _parse_terms(terms):
    rows = []
    for raw in terms:
        if not isinstance(raw, str):
            raise MaskError("MASK_INVALID_TERM")
        term, sep, preferred = raw.partition("=>")
        term, preferred = term.strip(), preferred.strip()
        if not term:
            raise MaskError("MASK_INVALID_TERM")
        if sep and (not re.fullmatch(r"\[[\w가-힣-]{1,64}\]", preferred) or _compact(term) in preferred):
            raise MaskError("MASK_INVALID_ALIAS")
        kind = "회사" if any(w in term for w in ("회사", "법인", "재단", "주식", "(주)")) else "인물"
        rows.append((term, kind, preferred))
    rows.sort(key=lambda r: len(_compact(r[0])), reverse=True)
    return rows


def mask(text: str, *, terms=(), mapping: Mapping | None = None, style: str = "numbered") -> MaskResult:
    """Mask credentials (one-way), listed terms and identifiers.

    style="numbered": reversible tokens like ``[전화1]`` recorded in ``mapping`` (created if None).
    style="label": one-way labels like ``[PHONE]`` (legal-intake compatible); terms become ``[NAME]``.
    Existing bracket tokens are left untouched, so masking is idempotent.
    """
    if not isinstance(text, str) or len(text) > MAX_CHARS:
        raise MaskError("MASK_INVALID_INPUT")
    if style not in ("numbered", "label"):
        raise MaskError("MASK_INVALID_STYLE")
    mapping = mapping if mapping is not None else Mapping()
    kinds: list[str] = []
    count = 0
    # 1) credentials, one-way, on the raw text
    for name, pattern in SECRET_PATTERNS:
        def secret(m, name=name):
            nonlocal count
            count += 1
            kinds.append("비밀값")
            return f"{m.group(1)}=[MASKED]" if name == "ASSIGNED_SECRET" else f"[MASKED_{name}]"
        text = pattern.sub(secret, text)
    # 2) terms + identifiers, detected on the normalized view, replaced in original coordinates
    view, positions = _view(text)
    protected = [(positions[a] if a < len(positions) else len(text),
                  positions[b - 1] + 1 if b - 1 < len(positions) else len(text))
                 for a, b in _protected(view)]
    spans: list[tuple[int, int, str, str]] = []  # start, end, kind, label
    for term, kind, preferred in _parse_terms(terms):
        pattern = re.compile(r"\s*".join(re.escape(c) for c in _compact(unicodedata.normalize("NFKC", term))))
        for m in pattern.finditer(view):
            start, end = positions[m.start()], positions[m.end() - 1] + 1
            if not _overlaps(start, end, spans) and not _overlaps(start, end, protected):
                spans.append((start, end, kind, preferred or "[NAME]"))
    for kind, label, pattern in PII_PATTERNS:
        for m in pattern.finditer(view):
            value = m.group()
            if kind == "사건번호" and m.group(1) in _NOT_CASE:
                continue
            if kind == "계좌" and (sum(c.isdigit() for c in value) < 10 or _MONEY_AFTER.match(view, m.end())):
                continue
            start, end = positions[m.start()], positions[m.end() - 1] + 1
            if not _overlaps(start, end, spans) and not _overlaps(start, end, protected):
                spans.append((start, end, kind, f"[{label}]"))
    # Assign tokens in reading order (first occurrence gets 1), then replace right to left.
    planned = []
    for start, end, kind, label in sorted(spans):
        value = text[start:end]
        if style == "label":
            token = label if label.isascii() else "[NAME]"
        else:
            token = mapping.token_for(kind, value, label if not label.isascii() else "")
        planned.append((start, end, token))
        kinds.append(kind)
        count += 1
    for start, end, token in reversed(planned):
        text = text[:start] + token + text[end:]
    return MaskResult(text, tuple(sorted(set(kinds))), count)


def unmask(text: str, mapping: Mapping) -> str:
    """Restore numbered tokens from ``mapping``. One-way tokens stay masked."""
    return TOKEN.sub(lambda m: mapping.entries.get(m.group(), {}).get("value", m.group()), text)


def contains_pii(text: str, *, terms=()) -> bool:
    return mask(text, terms=terms, style="label").changed
```

---

## 원본: modules/masking-unified/src/pii_mask/dpapi.py

```python
"""Optional encrypted persistence for ``Mapping`` (Windows DPAPI, current user). Copied from redact.py.

There is no plaintext fallback: on other systems ``save``/``load`` raise.
The map file must live outside any Git repository.
"""
from __future__ import annotations

import base64
import ctypes
import json
import os
from pathlib import Path
import tempfile

from .core import Mapping, TOKEN

FORMAT = "dpapi-user-v1"


def _crypt(data: bytes, *, decrypt: bool = False) -> bytes:
    if os.name != "nt":
        raise RuntimeError("Persistent reversible masking requires Windows DPAPI; plaintext fallback is disabled.")
    from ctypes import wintypes

    class _Blob(ctypes.Structure):
        _fields_ = [("length", wintypes.DWORD), ("data", ctypes.POINTER(ctypes.c_ubyte))]

    crypt = ctypes.WinDLL("crypt32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    function = crypt.CryptUnprotectData if decrypt else crypt.CryptProtectData
    function.argtypes = [ctypes.POINTER(_Blob), ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p,
                         ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(_Blob)]
    function.restype = wintypes.BOOL
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    kernel.LocalFree.restype = ctypes.c_void_p
    buffer = ctypes.create_string_buffer(data)
    source = _Blob(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_ubyte)))
    result = _Blob()
    if not function(ctypes.byref(source), None, None, None, None, 1, ctypes.byref(result)):
        raise RuntimeError("Cannot decrypt mapping on this Windows account/PC." if decrypt else "Cannot encrypt mapping.")
    try:
        return ctypes.string_at(result.data, result.length)
    finally:
        kernel.LocalFree(result.data)


def _inside_repo(path: Path) -> bool:
    return any((p / ".git").exists() for p in [path.parent, *path.parent.parents])


def save(mapping: Mapping, path) -> None:
    path = Path(path).resolve()
    if _inside_repo(path):
        raise ValueError("Mapping file must be outside any Git repository.")
    encrypted = _crypt(json.dumps(mapping.entries, ensure_ascii=False).encode("utf-8"))
    payload = json.dumps({"format": FORMAT, "ciphertext": base64.b64encode(encrypted).decode("ascii")})
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        temporary = Path(f.name)
        f.write(payload)  # only ciphertext reaches disk
    temporary.replace(path)


def load(path) -> Mapping:
    envelope = json.loads(Path(path).read_text(encoding="utf-8"))
    if envelope.get("format") != FORMAT:
        raise ValueError("Invalid mapping file; refusing plaintext or malformed state.")
    entries = json.loads(_crypt(base64.b64decode(envelope["ciphertext"], validate=True), decrypt=True))
    if not isinstance(entries, dict) or any(not TOKEN.fullmatch(k) or set(v) != {"kind", "value"}
                                            for k, v in entries.items()):
        raise ValueError("Invalid mapping file; refusing plaintext or malformed state.")
    return Mapping(entries)
```

---

## 원본: modules/masking-unified/tests/test_pii_mask.py

```python
# synthetic: every value is an invented or reserved fake; no real person, account or address.
import os

import pytest

from pii_mask import MaskError, Mapping, contains_pii, mask, unmask
from pii_mask import dpapi

FAKES = {
    "주민번호": "000000-1000000",
    "이메일": "user@example.com",
    "카드": "0000-0000-0000-0000",
    "사업자번호": "000-00-00000",
    "전화": "010-0000-0000",
    "사건번호": "2031가합0000",
    "주소": "가상특별시 누비구 별빛로 12",
    "차량번호": "00가0000",
    "계좌": "0000000000",
}


@pytest.mark.parametrize("kind, value", FAKES.items())
def test_each_identifier_kind_is_masked_and_restored(kind, value):
    m = Mapping()
    result = mask(f"앞 {value} 뒤", mapping=m)
    assert value not in result.text
    assert result.kinds == (kind,) and result.count == 1
    assert result.text == f"앞 [{kind}1] 뒤"
    assert unmask(result.text, m) == f"앞 {value} 뒤"


@pytest.mark.parametrize("text", [
    "2031년 4월 12일 회의",          # dates are not case numbers
    "보증금 1,000,000원",            # comma money is not an account
    "총 0000000000원",               # digits followed by currency
    "회의는 3층 12번 방",
])
def test_dates_and_money_are_not_identifiers(text):
    assert mask(text).count == 0


def test_label_style_matches_legal_intake_output():
    result = mask("연락처 user@example.com / 010-0000-0000", style="label")
    assert result.text == "연락처 [EMAIL] / [PHONE]"


def test_same_value_same_token_and_numbering():
    m = Mapping()
    text = mask("010-0000-0000 그리고 010-0000-0000, 02-000-0000", mapping=m).text
    assert text == "[전화1] 그리고 [전화1], [전화2]"


def test_idempotent_on_already_masked_text():
    m = Mapping()
    first = mask("메일 user@example.com", mapping=m).text
    assert mask(first, mapping=m).text == first
    assert mask("[PHONE] 와 [MASKED_GITHUB_TOKEN]").count == 0


def test_zero_width_and_fullwidth_are_detected_in_original_coordinates():
    raw = "번호 ０１０-００００-００００ 와 user​@example.com 끝"
    result = mask(raw, style="label")
    assert result.text == "번호 [PHONE] 와 [EMAIL] 끝"


def test_terms_with_and_without_alias():
    m = Mapping()
    result = mask("가나다 씨와 누비 주식회사가 만났다. 가 나 다 씨도.", terms=["가나다", "누비 주식회사 => [회사A]"], mapping=m)
    # spacing variants are matched too; each distinct raw value gets its own token (redact.py behaviour)
    assert result.text == "[인물1] 씨와 [회사A]가 만났다. [인물2] 씨도."
    assert "가나다" not in result.text
    assert unmask(result.text, m).startswith("가나다 씨와 누비 주식회사가")


@pytest.mark.parametrize("bad", ["", "  =>[x]", "가나다 => 가나다", "가나다 => [가나다]"])
def test_invalid_terms_rejected(bad):
    with pytest.raises(MaskError):
        mask("글", terms=[bad])


@pytest.mark.parametrize("secret, token", [
    ("sk-" + "a" * 24, "[MASKED_OPENAI_KEY]"),
    ("ghp_" + "b" * 24, "[MASKED_GITHUB_TOKEN]"),
    ("AKIA" + "C" * 16, "[MASKED_AWS_KEY]"),
])
def test_credentials_are_one_way(secret, token):
    m = Mapping()
    result = mask(f"키 {secret} 끝", mapping=m)
    assert result.text == f"키 {token} 끝"
    assert unmask(result.text, m) == result.text  # never recoverable
    assert m.entries == {}


def test_assigned_secret_keeps_key_name():
    assert mask('password = "abcdefgh12"').text == "password=[MASKED]"


def test_digits_of_a_key_never_reach_the_reversible_map():
    m = Mapping()
    mask("token: ghp_" + "1" * 30, mapping=m)
    assert all("1111" not in e["value"] for e in m.entries.values())


def test_mapping_repr_hides_values():
    m = Mapping()
    mask("user@example.com", mapping=m)
    assert "example" not in repr(m)


def test_contains_pii_and_invalid_input():
    assert contains_pii("010-0000-0000") and not contains_pii("평범한 문장")
    with pytest.raises(MaskError):
        mask(None)
    with pytest.raises(MaskError):
        mask("글", style="other")


@pytest.mark.skipif(os.name == "nt", reason="non-Windows behaviour only")
def test_dpapi_has_no_plaintext_fallback(tmp_path):
    with pytest.raises(RuntimeError, match="plaintext fallback is disabled"):
        dpapi.save(Mapping({"[전화1]": {"kind": "전화", "value": "010-0000-0000"}}), tmp_path / "map.json")
    assert not (tmp_path / "map.json").exists()


@pytest.mark.skipif(os.name != "nt", reason="Windows DPAPI round trip")
def test_dpapi_round_trip(tmp_path):
    m = Mapping()
    mask("010-0000-0000", mapping=m)
    dpapi.save(m, tmp_path / "map.json")
    assert "010" not in (tmp_path / "map.json").read_text(encoding="utf-8")
    assert dpapi.load(tmp_path / "map.json").entries == m.entries
```
