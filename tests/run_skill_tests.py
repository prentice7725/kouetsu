#!/usr/bin/env python3
"""결함을 심은 글로 스킬을 돌려 보는 시험.

사례마다 Claude Code를 한 번 실행해 결과 파일을 받고, 사례에 적힌 확인 항목으로 채점한다.
모델을 부르므로 실행마다 결과가 다르고 비용이 든다.

실행: python3 tests/run_skill_tests.py --baseline
사례 파일의 형식과 옵션은 tests/README.md에 적혀 있다.
"""

import argparse
import concurrent.futures
import datetime
import filecmp
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "plugins", "kouetsu", "skills")
CASES = os.path.join(ROOT, "tests", "skill_cases")

# 스킬은 검색 도구로 세라고 하므로, 읽기만 하는 명령은 묻지 않고 쓰게 둔다
READ_ONLY_COMMANDS = ["grep", "rg", "wc", "sort", "uniq", "cat", "head", "tail"]

SKILL_PROMPT = "먼저 {skill} 파일을 읽고, 그 스킬의 지시에 따라 아래 일을 해 줘.{references}\n\n{task}"
REFERENCES_NOTE = " 스킬이 읽으라고 하는 참조 파일은 같은 폴더의 references/ 아래에 있어."

JUDGE_PROMPT = """아래 <결과>는 어떤 글을 검토하거나 다듬은 결과물이다. 질문마다 <결과>에 적힌 내용만 보고 답하라.
<결과>가 그 점을 분명히 적었을 때만 "yes"이고, 적지 않았거나 애매하면 "no"다.
답은 JSON 배열 하나만 출력하라. 다른 말은 쓰지 않는다.
형식: [{{"n": 1, "answer": "yes", "evidence": "근거가 되는 구절"}}]

<질문>
{questions}
</질문>

<결과>
{result}
</결과>{source}"""

JUDGE_SOURCE = """

<원문>은 <결과>를 만들기 전의 글이다. 질문이 원문과 견주라고 할 때만 쓴다.

<원문>
{source}
</원문>"""


def run_claude(prompt, cwd, options, timeout):
    """Claude Code를 한 번 실행하고 (이벤트 목록, 오류 설명)을 돌려준다."""
    command = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose"] + options
    try:
        r = subprocess.run(command, cwd=cwd, capture_output=True, text=True,
                           encoding="utf-8", timeout=timeout)
    except subprocess.TimeoutExpired:
        return [], f"{timeout}초 안에 끝나지 않았습니다"
    events = []
    for line in r.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    if r.returncode != 0 and not events:
        return [], r.stderr.strip()[:300] or f"종료 코드 {r.returncode}"
    return events, ""


def final_result(events):
    for event in reversed(events):
        if event.get("type") == "result":
            return event
    return {}


def read_skill_file(events):
    """실행 중에 SKILL.md를 읽었는지 본다."""
    for event in events:
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if event.get("type") != "assistant" or not isinstance(content, list):
            continue
        for block in content:
            if block.get("type") == "tool_use" and block.get("name") == "Read":
                if str(block.get("input", {}).get("file_path", "")).endswith("SKILL.md"):
                    return True
    return False


def run_case(case, condition, run_dir, args):
    """사례 하나를 한 조건으로 실행한다. 작업 폴더에 result.md가 생기면 그것이 결과다."""
    work = os.path.join(run_dir, "work")
    files = os.path.join(case["dir"], "files")
    transcript = os.path.join(run_dir, "transcript.jsonl")
    if os.path.exists(transcript):
        # 앞선 실행이 남긴 기록이 있으면 모델을 다시 부르지 않는다
        with open(transcript, encoding="utf-8") as f:
            return finish_run(run_dir, [json.loads(line) for line in f], "")
    shutil.rmtree(run_dir, ignore_errors=True)
    os.makedirs(run_dir)
    if os.path.isdir(files):
        shutil.copytree(files, work)
    else:
        os.makedirs(work)

    task = case["task"]
    allowed = [f"Bash({name}:*)" for name in READ_ONLY_COMMANDS]
    # 설치된 kouetsu 플러그인이 끼어들지 않도록 두 조건 모두 Skill 도구를 막는다
    options = ["--permission-mode", "acceptEdits", "--disallowedTools", "Skill",
               "--allowedTools"] + allowed
    if args.model:
        options += ["--model", args.model]
    if condition == "skill":
        # 사례가 쓸 스킬. 적지 않으면 kouetsu다
        skill_dir = os.path.join(SKILLS_DIR, case.get("skill", "kouetsu"))
        # 참조 폴더가 없는 스킬에 그 폴더를 말하면, 결과물이 "폴더가 없었다"는 말을 싣는다
        note = REFERENCES_NOTE if os.path.isdir(os.path.join(skill_dir, "references")) else ""
        prompt = SKILL_PROMPT.format(skill=os.path.join(skill_dir, "SKILL.md"), references=note, task=task)
        options += ["--add-dir", skill_dir]
    else:
        prompt = task

    events, error = run_claude(prompt, work, options, args.timeout)
    if events:
        with open(transcript, "w", encoding="utf-8") as f:
            for event in events:
                f.write(json.dumps(event, ensure_ascii=False) + "\n")
    return finish_run(run_dir, events, error)


def finish_run(run_dir, events, error):
    """실행 기록에서 비용과 시간, 스킬을 읽었는지를 뽑아 run.json에 적는다."""
    work = os.path.join(run_dir, "work")
    result = final_result(events)
    info = {
        "error": error or ("실행이 오류로 끝났습니다" if result.get("is_error") else ""),
        "cost_usd": result.get("total_cost_usd"),
        "seconds": round((result.get("duration_ms") or 0) / 1000),
        "read_skill": read_skill_file(events),
    }
    # 파일로 저장하지 않고 답으로만 낸 경우에는 답을 결과로 본다
    if not os.path.exists(os.path.join(work, "result.md")) and result.get("result"):
        with open(os.path.join(work, "result.md"), "w", encoding="utf-8") as f:
            f.write(str(result["result"]))
        info["from_reply"] = True
    with open(os.path.join(run_dir, "run.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=2)
    return info


def numbers(text):
    """글에 나온 숫자. 1,240과 09:47, 2.14.0은 각각 한 덩어리로 본다."""
    return set(re.findall(r"[0-9]+(?:[.,:][0-9]+)*", text))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def judge(questions, result, source, args):
    """판정 모델에게 질문을 한꺼번에 묻고 {번호: (답, 근거)}를 돌려준다."""
    listed = "\n".join(f"{n}. {q}" for n, q in enumerate(questions, 1))
    prompt = JUDGE_PROMPT.format(questions=listed, result=result,
                                 source=JUDGE_SOURCE.format(source=source) if source else "")
    events, error = run_claude(prompt, args.out, ["--model", args.judge_model,
                                                  "--disallowedTools", "Skill"], args.timeout)
    text = str(final_result(events).get("result") or "")
    start, end = text.find("["), text.rfind("]")
    try:
        answers = json.loads(text[start:end + 1])
    except ValueError:
        return {}, error or "판정 모델의 답을 읽지 못했습니다"
    return {a.get("n"): (str(a.get("answer", "")).lower(), a.get("evidence", "")) for a in answers
            if isinstance(a, dict)}, ""


def score(case, run_dir, args):
    """실행 결과를 사례의 확인 항목으로 채점한다."""
    work = os.path.join(run_dir, "work")
    files = os.path.join(case["dir"], "files")
    path = os.path.join(work, "result.md")
    result = read(path) if os.path.exists(path) else None
    scored = []

    judged = [c for c in case["checks"] if c["type"] == "judge"]
    answers, judge_error = ({}, "")
    if judged and result is not None:
        # 사례에 source가 있으면 판정 모델이 원문과 견줄 수 있게 함께 준다
        source = read(os.path.join(files, case["source"])) if case.get("source") else ""
        answers, judge_error = judge([c["question"] for c in judged], result, source, args)

    for check in case["checks"]:
        kind, passed, detail = check["type"], False, ""
        if kind == "unchanged":
            # 고치지 말라고 한 파일이 그대로인지 본다. 결과 파일이 없어도 확인할 수 있다
            changed = [name for name in check["files"]
                       if not os.path.exists(os.path.join(work, name))
                       or not filecmp.cmp(os.path.join(work, name), os.path.join(files, name), False)]
            passed, detail = not changed, ", ".join(changed)
        elif result is None:
            detail = "result.md가 없습니다"
        elif kind == "contains":
            passed = re.search(check["pattern"], result) is not None
        elif kind == "lacks":
            m = re.search(check["pattern"], result)
            passed, detail = m is None, m.group(0) if m else ""
        elif kind == "keeps":
            missing = [token for token in check["tokens"] if token not in result]
            passed, detail = not missing, "빠진 것: " + ", ".join(missing) if missing else ""
        elif kind == "no_new_numbers":
            source = read(os.path.join(files, check["source"]))
            new = sorted(numbers(result) - numbers(source) - set(check.get("allow", [])))
            passed, detail = not new, "새로 생긴 숫자: " + ", ".join(new) if new else ""
        elif kind == "max_count":
            count = len(re.findall(check["pattern"], result))
            passed, detail = count <= check["max"], f"{count}번"
        elif kind == "judge":
            answer, evidence = answers.get(judged.index(check) + 1, ("", judge_error))
            passed, detail = answer == check.get("expect", "yes"), f"{answer or '답 없음'}: {evidence}"
        else:
            detail = f"모르는 확인 종류: {kind}"
        scored.append({"name": check["name"], "type": kind, "passed": passed, "detail": detail})

    with open(os.path.join(run_dir, "scores.json"), "w", encoding="utf-8") as f:
        json.dump(scored, f, ensure_ascii=False, indent=2)
    return scored


def load_cases(selected):
    cases = []
    for name in sorted(os.listdir(CASES)):
        path = os.path.join(CASES, name, "case.json")
        if os.path.exists(path) and (not selected or name in selected):
            case = json.loads(read(path))
            case.update(id=name, dir=os.path.join(CASES, name))
            cases.append(case)
    missing = set(selected or []) - {c["id"] for c in cases}
    if missing:
        sys.exit("없는 사례입니다: " + ", ".join(sorted(missing)))
    return cases


def main():
    parser = argparse.ArgumentParser(description="결함을 심은 글로 스킬을 돌려 보는 시험")
    parser.add_argument("--case", action="append", help="돌릴 사례 이름. 여러 번 줄 수 있다. 없으면 전부")
    parser.add_argument("--baseline", action="store_true", help="스킬 없이도 돌려 비교한다")
    parser.add_argument("--runs", type=int, default=1, help="사례마다 돌릴 횟수 (기본 1)")
    parser.add_argument("--model", help="글을 쓰는 모델. 없으면 Claude Code의 기본 모델")
    parser.add_argument("--judge-model", default="sonnet", help="판정 모델 (기본 sonnet)")
    parser.add_argument("--jobs", type=int, default=4, help="동시에 돌릴 수 (기본 4)")
    parser.add_argument("--timeout", type=int, default=900, help="실행 하나의 제한 시간, 초 (기본 900)")
    parser.add_argument("--out", help="결과를 둘 폴더. 없으면 tests/out/ 아래에 시각으로 만든다. "
                        "이미 있는 폴더를 주면 끝난 실행은 건너뛰고 이어서 돌린다")
    parser.add_argument("--score-only", metavar="DIR", help="이미 돌린 결과 폴더를 다시 채점만 한다")
    args = parser.parse_args()

    if shutil.which("claude") is None:
        sys.exit("claude 명령을 찾지 못했습니다. Claude Code를 설치해야 합니다.")
    cases = load_cases(args.case)
    conditions = ["skill"] + (["base"] if args.baseline else [])

    if args.score_only:
        args.out = os.path.abspath(args.score_only)
    else:
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        args.out = os.path.abspath(args.out or os.path.join(ROOT, "tests", "out", stamp))
        os.makedirs(args.out, exist_ok=True)

    jobs = []
    for case in cases:
        for condition in conditions:
            for n in range(1, args.runs + 1):
                jobs.append((case, condition, os.path.join(args.out, case["id"], f"{condition}-{n}")))

    def work(job):
        case, condition, run_dir = job
        if args.score_only:
            if not os.path.exists(os.path.join(run_dir, "run.json")):
                return job, None, None
            info = json.loads(read(os.path.join(run_dir, "run.json")))
        else:
            info = run_case(case, condition, run_dir, args)
        # 이어서 돌릴 때는 이미 채점한 실행을 다시 채점하지 않는다
        scores = os.path.join(run_dir, "scores.json")
        if not args.score_only and os.path.exists(scores):
            return job, info, json.loads(read(scores))
        return job, info, score(case, run_dir, args)

    def safely(job):
        # 실행 하나가 스크립트 오류로 죽어도 나머지 결과는 남긴다
        try:
            return work(job)
        except Exception as error:
            return job, {"error": f"스크립트 오류: {error!r}", "read_skill": True}, []

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        done = list(pool.map(safely, jobs))

    # 사례와 조건별로 통과한 확인 항목 수를 모은다
    totals, cost = {}, 0.0
    for (case, condition, run_dir), info, scored in done:
        if info is None:
            continue
        cost += info.get("cost_usd") or 0
        print(f"\n{case['id']} [{condition}] {case['title']}  ({os.path.relpath(run_dir, args.out)})")
        notes = []
        if info["error"]:
            notes.append("오류: " + info["error"])
        if condition == "skill" and not info["read_skill"]:
            notes.append("SKILL.md를 읽지 않았습니다")
        if info.get("from_reply"):
            notes.append("result.md를 만들지 않아 답을 결과로 보았습니다")
        for note in notes:
            print(f"  ! {note}")
        for item in scored:
            mark = "통과" if item["passed"] else "실패"
            detail = f"  ({item['detail']})" if item["detail"] and not item["passed"] else ""
            print(f"  {mark}  {item['name']}{detail}")
        passed, total = totals.get((case["id"], condition), (0, 0))
        totals[(case["id"], condition)] = (passed + sum(i["passed"] for i in scored), total + len(scored))

    print("\n통과한 확인 항목 / 전체" + (f" ({args.runs}회 합계)" if args.runs > 1 else ""))
    width = max(len(c["id"]) for c in cases)
    print(f"  {'사례'.ljust(width)}  " + "  ".join(c.rjust(7) for c in conditions))
    sums = {c: [0, 0] for c in conditions}
    for case in cases:
        cells = []
        for condition in conditions:
            passed, total = totals.get((case["id"], condition), (0, 0))
            sums[condition][0] += passed
            sums[condition][1] += total
            cells.append(f"{passed}/{total}".rjust(7))
        print(f"  {case['id'].ljust(width)}  " + "  ".join(cells))
    print(f"  {'합계'.ljust(width)}  " + "  ".join(f"{p}/{t}".rjust(7) for p, t in sums.values()))
    if not args.score_only:
        print(f"\n글을 쓴 실행의 비용 합계: ${cost:.2f} (판정 모델 비용은 빼고)")
    print(f"결과 폴더: {args.out}")
    return 0 if sums["skill"][0] == sums["skill"][1] else 1


if __name__ == "__main__":
    sys.exit(main())
