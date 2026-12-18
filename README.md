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

## 개발 내용

| 순서 | 날짜·시간 (KST) | 개발 항목 | 핵심 구현 내용 | 검증 결과 |
|---|---|---|---|---|
| **1** | 2026-12-18 16:23 | **Legal 엔진의 정신건강의학과 스키마 치환** | 기존 PostgreSQL·pgvector 검색 구조를 재사용하고, 법률 문서 분류를 **복약 안내·문진 항목·건강 FAQ**로 교체했습니다. 출처 메타데이터와 합성 문서 12건을 적용하고 기존 입력·마스킹 규칙의 도메인 용어를 조정했습니다. | **34개 시험 통과**, 재적재 중복 0건, 합성 검색 평가 **12/12 문항 Top-5 적중**. [검증 기록](https://github.com/ai-agent-orchestrator/medical-Psychiatry/blob/codex/psych-domain-swap/SOURCES.md) |
