# 정신과 도메인 팩: 아이디어 저장소 (비공개)

<p align="center">
  <img src="docs/teaser/tarot-teaser.gif" alt="Karmic Resonance 티저: 은둔자의 등불, 탑의 붕괴, 다시 떠오르는 별. 마지막에 타로 보기, 루미의 Dilemma, 흰색 문 WAY OUT으로 이어진다." width="960">
</p>

<p align="center"><em>Your story is still unfolding.</em><br>고요에서 균열로, 균열에서 빛으로.</p>

<p align="center">
  <a href="https://ai-agent-orchestrator.github.io/karmic-resonance/tarot/"><strong>✧ 타로 보기</strong></a>
  &nbsp; · &nbsp;
  <a href="https://ai-agent-orchestrator.github.io/explore-your-little-universe/"><strong>☾ 루미의 Dilemma · 일상해결 보기</strong></a>
  &nbsp; · &nbsp;
  <a href="#way-out"><strong>🚪 WAY OUT · 정신과·상담</strong></a>
</p>

[인터랙티브 티저 원본](docs/teaser/tarot-teaser.html) · 16초, 재생·탐색·선택형 사운드 지원. HTML 파일을 내려받아 브라우저에서 열면 마지막 세 선택지를 직접 고를 수 있다.

<a id="way-out"></a>
**WAY OUT — 흰색 문.** 정신건강의학과·심리상담으로 이어지는 진입 화면의 시안이다. 현재는 아래 도메인 팩의 설계와 연결되며, 실제 진료·상담 예약 연결은 준비 단계다.

---

리서치·법률과 같은 필터 엔진을 정신과에 쓰기 위한 **도메인 팩 아이디어를 차곡차곡 쌓는 곳**. 지금은 초안(draft idea)만 둔다. 코드는 설계 게이트(D1–D7, R-035)가 확정된 뒤에 만든다.

## 규칙
- **비공개.** 상용 버전의 일부다(R-036). 공개 저장소·README·이슈에 옮기지 않는다(R-031).
- **실제 환자 자료는 이 저장소에 절대 넣지 않는다.** 예시는 모두 지어낸 합성 문장으로 쓰고, 파일 첫 줄에 `synthetic`을 쓴다. 실자료는 대표 PC에서 로컬 마스킹 후에만 다룬다.
- 이 도구는 **진단·예측을 하지 않는다.** 의료진이 놓치지 않게 근거 문장을 보여 주는 것까지만 한다. 판단은 의료진이 한다.
- 실시간 위협은 이 도구의 일이 아니다. 병원 안전 절차와 112가 먼저다.

## 현장 관찰
`docs/field-notes/README.md`: 병원에서 본 일하는 방식(환자 정보 없이). 아이디어와 시장 판단의 근거.

## 먼저 읽기
`docs/DOMAIN_PACK_OVERVIEW.md`: 엔진에 어떻게 붙는지, 팩에 들어갈 칸, 원칙.

- `docs/VALIDATED_INSTRUMENTS.md`: 근거 기준으로 쓸 전문가 검증 도구 후보(라이선스 확인 전).
- `docs/REGULATORY_QUESTIONS.md`: 상용화 전에 반드시 확인할 규제·개인정보·책임 질문.

## HITL GraphRAG 확장 설계

[승인 기반 개발 설계서](docs/HITL_GRAPHRAG_DEVELOPMENT_PLAN.md) · 2026-11-19 · 확장 설계 후보

자동 차팅, 문진 브리핑, 복약 불편 문의 접수, 경과·지침 검색, 교육 콘텐츠를 전문의 승인 흐름으로 연결한다. Neo4j 표준 개념 허브, LangGraph 중단·재개, `SimpleKGPipeline` 검수 전용 적재, 원문·버전·발송 통제와 12주 MVP 검증 계획을 담았다.

기존 [개발 초안](docs/DEVELOPMENT_DRAFT.md)과 P-001~P-009의 원칙을 유지한다. 실제 환자 자료와 실행 코드는 없으며 D1–D7 확정 전 구현하지 않는다. 차트 확정과 환자 제공 승인은 분리한다.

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
| P-009 | 진료 녹취 → 받아쓰기 → 요약 → 저장(로컬 STT 기본, 위험 신호 맨 위) | 초안 | `docs/ideas/P-009-session-recording.md` |
| P-010 | 하이브리드 LLM 라우팅(게이트 우선, 최상 티어는 검수 전용) | 초안 | `docs/ideas/P-010-hybrid-llm-routing.md` · 전체 설계 `docs/HYBRID_LLM_ROUTING_V2.md` |

## 새 아이디어 쓰는 법
`docs/ideas/P-0NN-<짧은 이름>.md`에 4칸만 쓴다: **무엇** / **왜**(현장 문제) / **어떻게**(엔진의 어느 부품에 붙나) / **조심할 점**(오탐·낙인·규제·보안). 그리고 위 표에 한 줄 추가한다.

관련 결정(본 저장소 `my-google-research-w-filter`): R-031, R-033, R-035, R-036, R-037.

## Market positioning 및 전체 브랜치 문서

- [비동기 비용설계 개발안](docs/ASYNC_COST_DESIGN.md): 자원별 동시성·6중 비용 게이트·멱등 적재·장애 복구·합성 평가.

- [Market positioning](docs/MARKET_POSITIONING.md): 타깃 시장·실무 차별화·근거 경로 및 예외 검수 시연.
- [모든 브랜치 통합 문서](docs/branch-snapshots/README.md): 각 원격 브랜치의 문서와 소스를 브랜치별 Markdown으로 보존.
