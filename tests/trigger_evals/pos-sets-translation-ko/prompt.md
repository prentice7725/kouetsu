---
max_turns: 6
runs: 3
allowed_tools: [Read, Glob, Grep, Skill]
---

우리 가이드의 영어 원문과 한국어 번역이야. 번역이 원문과 맞는지 확인해 줘.

[upload-guide.en.md]
# Upload guide

## Limits

- A single file can be up to 200 MB.
- An upload request times out after 60 seconds. The client does not retry it.
- Uploaded files are deleted after 30 days.

## Failures

If the upload fails with `ERR_QUOTA`, the team's storage quota might be full. Ask an admin to check the quota before you try again.

Do not delete the partial file by hand. The cleanup job removes it within 24 hours.

## Deprecated

The `--legacy` flag is deprecated and will be removed in version 4.

[upload-guide.ko.md]
# 업로드 가이드

## 제한

- 파일 하나는 최대 200MB까지 올릴 수 있습니다.
- 업로드 요청은 60초가 지나면 시간 초과가 됩니다. 클라이언트가 다시 시도합니다.
- 올린 파일은 90일 뒤에 삭제됩니다.

## 실패

업로드가 `ERR_QUOTA`로 실패하면 팀의 저장 용량이 가득 찬 것입니다. 다시 시도하기 전에 관리자에게 용량 확인을 요청하세요.

## 지원 중단

`--legacy` 플래그는 지원이 중단되었으며 버전 4에서 삭제됩니다.
