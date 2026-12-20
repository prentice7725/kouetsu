---
max_turns: 6
runs: 3
allowed_tools: [Read, Glob, Grep, Skill]
---

아래 두 문서가 서로 맞는지 대조해 줘. 어디가 어긋나는지만 알려 주면 돼.

[README.md]
업로드 요청의 시간 제한은 60초입니다. 올린 파일은 90일 뒤에 지워집니다. 장애가 나면 runbook.md를 따르세요.

[runbook.md]
업로드가 30초 안에 끝나지 않으면 시간 초과로 실패합니다. 파일 보관 기간은 30일입니다. 복구 절차는 recovery.md에 있습니다.
