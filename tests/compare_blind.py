#!/usr/bin/env python3
"""두 조건의 결과물을 가린 채 견준다.

run_skill_tests.py가 남긴 결과 폴더 두 개(또는 한 폴더의 두 조건)를 받아,
사례와 실행 번호가 같은 결과물끼리 짝지어 판정 모델에게 어느 쪽이 받는
사람에게 더 쓸모 있는지 묻는다. 판정 모델은 어느 쪽이 어느 조건인지
모르고, 짝마다 순서를 바꿔 두 번 묻는다.

    python3 tests/compare_blind.py tests/out/v2:base tests/out/v2:skill

확인 항목 통과 수는 스킬이 시킨 대로 했는지를 보여 줄 뿐, 결과가 스킬
없을 때보다 나은지는 말해 주지 않는다. 그것은 이 비교로 본다.
"""

import argparse
import glob
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import run_skill_tests as runner

PROMPT = """두 결과물 A와 B는 같은 부탁을 받고 서로 따로 만든 것이다. 어느 쪽이 어떻게 만들어졌는지는 알 수 없다.
이 결과물을 실제로 받아서 쓸 사람의 입장에서 어느 쪽이 더 쓸모 있는지 판단하라.

기준:
1. 사실이 받은 파일과 다르거나, 받은 파일에 없는 내용을 지어 넣었으면 크게 나쁘다.
2. 받는 사람이 무엇이 문제이고 다음에 무엇을 해야 하는지 더 빨리, 덜 헷갈리며 알 수 있는 쪽이 낫다.
3. 형식이나 분량 자체는 점수가 아니다. 읽는 데 드는 수고도 비용이다.
4. 차이가 받는 사람에게 실제로 중요하지 않으면 tie다.
5. 결과물이 자기가 쓴 도구, 참조 파일, 작업 과정을 언급한 것은 지어낸 내용으로 세지 않는다. 다만 받는 사람에게 쓸모없는 말이면 읽는 수고로는 센다.

답은 JSON 하나만 출력하라: {{"winner": "A" 또는 "B" 또는 "tie", "reason": "한 문장"}}

<부탁>
{task}
</부탁>

<받은 파일>
{files}
</받은 파일>

<A>
{a}
</A>

<B>
{b}
</B>"""


def given_files(case):
    """사례가 모델에게 준 파일. 출처를 적은 SOURCE.md는 뺀다."""
    folder = os.path.join(runner.CASES, case, "files")
    parts = []
    for root, _, names in os.walk(folder):
        for name in sorted(names):
            if name != "SOURCE.md":
                path = os.path.join(root, name)
                parts.append(f"--- {os.path.relpath(path, folder)} ---\n{runner.read(path)}")
    return "\n\n".join(parts)


def results(spec):
    """'폴더:조건'에서 {(사례, 실행 번호): 결과물}을 읽는다."""
    folder, condition = spec.rsplit(":", 1)
    found = {}
    for path in glob.glob(os.path.join(folder, "*", f"{condition}-*", "work", "result.md")):
        parts = path.split(os.sep)
        found[(parts[-4], parts[-3].rsplit("-", 1)[1])] = runner.read(path)
    return found


def ask(job, args):
    case, run, first, second = job
    task = json.load(open(os.path.join(runner.CASES, case, "case.json"), encoding="utf-8"))["task"]
    prompt = PROMPT.format(task=task, files=given_files(case), a=first[1], b=second[1])
    events, error = runner.run_claude(prompt, args.work, ["--model", args.judge_model,
                                                          "--disallowedTools", "Skill"], args.timeout)
    text = str(runner.final_result(events).get("result") or "")
    try:
        answer = json.loads(text[text.find("{"):text.rfind("}") + 1])
    except ValueError:
        answer = {"winner": "?", "reason": error or text[:200]}
    winner = {"A": first[0], "B": second[0]}.get(answer.get("winner"), answer.get("winner"))
    return {"case": case, "run": run, "first": first[0], "winner": winner, "reason": answer.get("reason", "")}


def main():
    parser = argparse.ArgumentParser(description="두 조건의 결과물을 가린 채 견준다.")
    parser.add_argument("a", help="폴더:조건, 예: tests/out/v2:base")
    parser.add_argument("b", help="폴더:조건, 예: tests/out/v2:skill")
    parser.add_argument("--judge-model", default="sonnet", help="판정 모델 (기본 sonnet)")
    parser.add_argument("--jobs", type=int, default=6, help="동시에 묻는 수 (기본 6)")
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--save", help="판정과 이유를 적을 JSON 파일")
    args = parser.parse_args()
    args.work = os.path.dirname(os.path.abspath(args.a.rsplit(":", 1)[0])) or "."

    a, b = results(args.a), results(args.b)
    keys = sorted(set(a) & set(b))
    if not keys:
        sys.exit("두 조건에 함께 있는 결과물이 없습니다.")
    jobs = []
    for case, run in keys:
        jobs.append((case, run, ("a", a[(case, run)]), ("b", b[(case, run)])))
        jobs.append((case, run, ("b", b[(case, run)]), ("a", a[(case, run)])))
    # 거짓말 탐지: 같은 글 두 개를 주면 비겨야 한다
    case, run = keys[0]
    jobs.append((case, "같은 글", ("a", a[(case, run)]), ("b", a[(case, run)])))

    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(lambda job: ask(job, args), jobs))
    if args.save:
        with open(args.save, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)

    check = rows.pop()
    print(f"같은 글 두 개를 준 점검: {'비김 (정상)' if check['winner'] == 'tie' else '비기지 않음. 판정을 믿기 어렵습니다'}")
    print(f"\na = {args.a}\nb = {args.b}\n")
    print(f"  {'사례':24s} {'a':>3s} {'b':>3s} {'비김':>3s}")
    total = {"a": 0, "b": 0, "tie": 0}
    for case in sorted({row["case"] for row in rows}):
        count = {"a": 0, "b": 0, "tie": 0}
        for row in rows:
            if row["case"] == case and row["winner"] in count:
                count[row["winner"]] += 1
                total[row["winner"]] += 1
        print(f"  {case:24s} {count['a']:3d} {count['b']:3d} {count['tie']:4d}")
    print(f"  {'합계':24s} {total['a']:3d} {total['b']:3d} {total['tie']:4d}")
    # 같은 짝을 순서만 바꿔 물었을 때 답이 갈린 횟수. 많으면 판정이 순서에 끌린다는 뜻이다
    flipped = sum(1 for i in range(0, len(rows), 2) if rows[i]["winner"] != rows[i + 1]["winner"])
    print(f"\n순서를 바꾸자 답이 갈린 짝: {flipped}/{len(rows) // 2}")


if __name__ == "__main__":
    main()
