## 개발 내용

| 순서 | 날짜·시간 (KST) | 개발 항목 | 핵심 구현 내용 | 검증 결과 |
|---|---|---|---|---|
| **1** | 2026-12-18 16:23 | **정신건강의학과 스키마 적용 · 메인 엔진 개발 완료** | 문서마다 ID, 제목, 출처, 버전, 라이선스, 임베딩 모델을 기록해 검색 결과에서 원본 문서를 확인할 수 있습니다.<br><br>**문서 적재** — 합성 문서 12건을 문단 단위로 읽고, 제목과 합성 자료 표식을 제외합니다. 검사를 통과한 본문을 청크와 벡터로 저장합니다. 같은 문서를 다시 적재하면 기존 청크를 갱신해 중복을 방지합니다.<br><br>**문서 검색** — PostgreSQL·pgvector에서 질문과 가까운 문서 청크를 최대 5개 찾습니다. 전체 문서 또는 지정한 분류에서 검색할 수 있으며, 결과에 원문 발췌와 출처 정보를 포함합니다.<br><br>**입력 검사·개인정보 마스킹** — 기존 프롬프트 주입·비밀 정보 요청 검사에 정신건강 주제 규칙을 적용했습니다. 문서 적재 시 의심 문단을 걸러내고, 환자·보호자 등 역할 뒤에 적힌 이름과 전화번호·이메일·주민등록번호를 마스킹합니다. | PostgreSQL 16.15·pgvector 0.8.6에서 자동 시험 34개가 통과했습니다. 문서 12건을 다시 적재해도 중복이 없었고, 합성 평가 질문 12개 모두 기대 문서가 상위 5개에 포함됐습니다. [검증 기록](https://github.com/ai-agent-orchestrator/medical-Psychiatry/blob/codex/psych-domain-swap/SOURCES.md) |

<p align="center">
  <a href="docs/teaser/Karmic-Resonance-30s-EN.mp4"><img src="docs/teaser/Karmic-Resonance-30s-EN.gif" alt="Karmic Resonance" width="960"></a>
</p>

<p align="center">
  <a href="https://ai-agent-orchestrator.github.io/karmic-resonance/"><strong>✦ Enter Karmic Resonance ↗</strong></a>
</p>

<p align="center">
  <a href="docs/teaser/Karmic-Resonance-30s.mp4"><img src="docs/teaser/Karmic-Resonance-30s.gif" alt="Karmic Resonance" width="960"></a>
</p>


<img width="440" height="440" alt="doctor-penguin-medicine" src="https://github.com/user-attachments/assets/a34df79d-d3b2-4cf6-951c-5a0590af0701" />


<p align="center">
  <img src="docs/teaser/tarot-teaser.gif?v=2" alt="Karmic Resonance" width="960">
</p>

기존 **16초 티저는 보존**하고, 새 **30초 완성본도 [README](https://github.com/ai-agent-orchestrator/medical-Psychiatry#readme)에 함께 추가**했습니다.

원본 8장·서사·음악·마지막 세 선택지를 담았습니다. 핵심 3장은 Wan2.2, 나머지는 원본에 움직임을 합성했습니다.
