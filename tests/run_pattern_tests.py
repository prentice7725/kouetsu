#!/usr/bin/env python3
"""참조 파일의 검색 패턴을 시험 문장에 돌려 보는 회귀 시험.

실행: python3 tests/run_pattern_tests.py
시험 문장 파일의 형식은 tests/README.md에 적혀 있다.
"""

import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFERENCES = os.path.join(ROOT, "plugins", "kouetsu", "skills", "kouetsu", "references")
# 참조 파일이 아닌 곳에 패턴이 있는 경우: 시험 파일 이름 → 패턴이 적힌 파일
OTHER_FILES = {"sets": os.path.join(ROOT, "plugins", "kouetsu", "skills", "kouetsu-sets", "SKILL.md")}
FIXTURES = os.path.join(ROOT, "tests", "patterns")

# 코드 스팬: 백틱 두 개로 감싼 것(안에 백틱이 들어갈 때)과 한 개로 감싼 것
CODE_SPAN = re.compile(r"``(.+?)``|`([^`]+)`")
# 이 낱말 뒤에 오는 코드 스팬은 검색 패턴으로 본다
MARKER = re.compile(r"[Ss]earch|[Pp]attern")
LINE = re.compile(r"^(\+|-|\?[+-](?:grep|rg)?|=[0-9]+) (.*)$")


def span_text(match):
    """코드 스팬의 내용. 백틱 두 개짜리는 양 끝 공백이 구분용이므로 뗀다."""
    if match.group(1) is not None:
        return match.group(1).strip()
    return match.group(2)


def read_reference(path):
    """참조 파일에서 (모든 코드 스팬, 검색 패턴으로 보이는 스팬)을 뽑는다."""
    spans, candidates = set(), []
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, 1):
            for m in CODE_SPAN.finditer(line):
                spans.add(span_text(m))
            # 예외로 든 예문은 패턴이 아니므로 "Exception:" 앞까지만 본다
            body = line.split("Exception:")[0]
            marker = MARKER.search(body)
            for m in CODE_SPAN.finditer(body):
                text = span_text(m)
                after_marker = marker is not None and m.start() > marker.start()
                if after_marker or "|" in text:
                    candidates.append((number, text))
    return spans, candidates


def read_fixture(path):
    """시험 문장 파일을 읽어 (패턴 목록, 제외 목록, 형식 오류)를 돌려준다."""
    sections, ignored, errors = [], set(), []
    name = os.path.basename(path)
    with open(path, encoding="utf-8") as f:
        for number, raw in enumerate(f, 1):
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            if line.startswith("@ ") or line.startswith("! "):
                m = CODE_SPAN.fullmatch(line[2:])
                if m is None:
                    errors.append(f"{name}:{number} 패턴을 백틱으로 감싸야 합니다")
                    continue
                if line[0] == "!":
                    ignored.add(span_text(m))
                else:
                    sections.append({"pattern": span_text(m), "line": number, "cases": []})
                continue
            m = LINE.match(line)
            if m is None:
                errors.append(f"{name}:{number} 읽을 수 없는 줄입니다: {line}")
            elif not sections:
                errors.append(f"{name}:{number} 문장 앞에 패턴 줄(@)이 없습니다")
            else:
                sections[-1]["cases"].append((number, m.group(1), m.group(2)))
    return sections, ignored, errors


def utf8_locale():
    """grep이 글자 단위로 세는 로캘을 찾는다. 한글 한 글자가 `^.$`에 걸려야 한다."""
    for name in ("C.UTF-8", "C.utf8", "en_US.UTF-8"):
        env = dict(os.environ, LC_ALL=name)
        r = subprocess.run(["grep", "-c", "-E", "^.$"], input="가\n",
                           capture_output=True, text=True, encoding="utf-8", env=env)
        if r.stdout.strip() == "1":
            return env
    sys.exit("UTF-8 로캘을 찾지 못했습니다. grep이 한글을 글자 단위로 세지 못합니다.")


def count_matches(engine, env, pattern, texts):
    """문장마다 걸린 횟수를 센다. 줄 수가 아니라 걸린 곳의 수다."""
    if engine == "grep":
        command = ["grep", "-E", "-o", "-n", "-e", pattern]
    else:
        command = ["rg", "--no-config", "-o", "-n", "-e", pattern, "-"]
    r = subprocess.run(command, input="\n".join(texts) + "\n",
                       capture_output=True, text=True, encoding="utf-8", env=env)
    if r.returncode > 1:
        return None, r.stderr.strip()
    counts = [0] * len(texts)
    for out in r.stdout.splitlines():
        counts[int(out.split(":", 1)[0]) - 1] += 1
    return counts, ""


def judge(kind, count, engine):
    """(실패 사유, 알려진 문제 설명) 가운데 해당하는 것을 돌려준다."""
    if kind.startswith("?"):
        # `?-rg`처럼 도구 이름이 붙으면 그 도구에서만 알려진 문제이고, 다른 도구에서는 보통 줄이다
        named = kind[2:]
        if named and named != engine:
            kind = kind[1]
        else:
            kind = kind[:2]
    if kind == "+" and count == 0:
        return "걸려야 하는데 걸리지 않았습니다", None
    if kind == "-" and count > 0:
        return f"걸리면 안 되는데 {count}번 걸렸습니다", None
    if kind.startswith("=") and count != int(kind[1:]):
        return f"{kind[1:]}번 걸려야 하는데 {count}번 걸렸습니다", None
    if kind == "?+":
        if count > 0:
            return "누락으로 적어 둔 문장이 이제 걸립니다. `+`로 바꾸세요", None
        return None, "누락"
    if kind == "?-":
        if count == 0:
            return "오탐으로 적어 둔 문장이 이제 걸리지 않습니다. `-`로 바꾸세요", None
        return None, "오탐"
    return None, None


def main():
    env = utf8_locale()
    engines = ["grep"] + (["rg"] if shutil.which("rg") else [])
    failures, known = [], {}

    for name in sorted(os.listdir(FIXTURES)):
        if not name.endswith(".txt"):
            continue
        reference = OTHER_FILES.get(name[:-4], os.path.join(REFERENCES, name[:-4] + ".md"))
        if not os.path.exists(reference):
            failures.append(f"{name} 짝이 되는 참조 파일이 없습니다: {os.path.basename(reference)}")
            continue
        spans, candidates = read_reference(reference)
        sections, ignored, errors = read_fixture(os.path.join(FIXTURES, name))
        failures.extend(errors)
        ref_name = os.path.basename(reference)

        # 시험 파일의 패턴은 참조 파일에 글자 그대로 있어야 한다
        tested = set()
        for s in sections:
            where = f"{name}:{s['line']}"
            if s["pattern"] in tested:
                failures.append(f"{where} 같은 패턴이 두 번 나옵니다")
            tested.add(s["pattern"])
            if s["pattern"] not in spans:
                failures.append(f"{where} 이 패턴이 {ref_name}에 없습니다. "
                                f"참조 파일을 고쳤으면 이 줄도 같이 고치세요: {s['pattern']}")
            if not any(k == "+" or (k.startswith("=") and int(k[1:]) > 0) for _, k, _ in s["cases"]):
                failures.append(f"{where} 걸려야 하는 문장(+)이 하나도 없습니다")

        # 참조 파일의 패턴마다 시험 문장이 있어야 한다
        for number, text in candidates:
            if text not in tested and text not in ignored:
                failures.append(f"{ref_name}:{number} 이 패턴의 시험 문장이 {name}에 없습니다: {text}")

        sentences = 0
        for s in sections:
            texts = [text for _, _, text in s["cases"]]
            sentences += len(texts)
            if not texts:
                continue
            for engine in engines:
                counts, error = count_matches(engine, env, s["pattern"], texts)
                if counts is None:
                    failures.append(f"{name}:{s['line']} [{engine}] 패턴을 읽지 못했습니다: {error}")
                    continue
                for (number, kind, text), count in zip(s["cases"], counts):
                    failure, issue = judge(kind, count, engine)
                    if failure:
                        failures.append(f"{name}:{number} [{engine}] {failure}: {text}")
                    if issue:
                        known.setdefault((name, number, issue, text), []).append(engine)
        print(f"{ref_name}: 패턴 {len(sections)}개, 문장 {sentences}개")

    print(f"검색 도구: {', '.join(engines)}" + ("" if "rg" in engines else " (rg가 없어 건너뜀)"))
    if known:
        print(f"\n알려진 문제 {len(known)}건 (실패로 세지 않음)")
        for (name, number, issue, text), found in sorted(known.items()):
            only = "" if len(found) == len(engines) else f" [{', '.join(found)}만]"
            print(f"  {name}:{number} {issue}{only}: {text}")
    if failures:
        print(f"\n실패 {len(failures)}건")
        for failure in failures:
            print(f"  {failure}")
        return 1
    print("\n실패 없음")
    return 0


if __name__ == "__main__":
    sys.exit(main())
