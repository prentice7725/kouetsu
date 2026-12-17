# kouetsu

[English](README.md) | 한국어 | [日本語](README.ja.md)

kouetsu는 남이 읽을 글을 위한 Claude 플러그인입니다. 이름은 일본어 校閲(교열)에서 왔습니다. 글을 내보내기 전에 사실관계와 앞뒤가 맞는지 확인하는 편집 작업을 뜻합니다. AI 말투로 들리는 단어를 찾아 지우는 대신, 독자가 무엇을 대신 치르게 되는지를 내용, 명확성, 표면 패턴 순서로 Claude가 점검하게 합니다.

## 여기서 말하는 슬롭

슬롭은 쓰는 쪽이 아낀 수고를 읽는 쪽이 대신 치르는 글입니다. 독자가 무엇이 맞는지, 무엇이 중요한지, 문장이 무슨 뜻인지를 직접 가려내야 합니다. 사람이 쓴 글도 슬롭일 수 있고, 모델이 쓴 글이라고 슬롭인 것은 아닙니다.

스킬은 세 층을 순서대로 점검합니다. 위층이 비어 있으면 아래층을 고쳐도 소용이 없기 때문입니다.

1. 내용: 전할 것이 있고, 쓴 사람이 그것을 책임질 수 있는가
2. 명확성: 문장을 해독 없이 읽을 수 있는가
3. 표면: 독자가 읽기 전에 넘겨버릴 상투 패턴이 있는가. 예를 들어 "단순한 X가 아니라 Y입니다"나, 문단 내용을 되풀이하기만 하는 마무리 문장

## 언제 불리는가

남이 읽을 글을 쓰거나, 고쳐 쓰거나, 검토해 달라고 하면 Claude가 이 스킬을 불러옵니다. 스킬 이름을 말하지 않아도 됩니다. PR 설명, 커밋 메시지, README, 설계서, 사양서, 장애 회고, 런북, 오류 메시지, 도구 설명, 보고서, 제안서, 메일, 팀 공지가 그 예입니다. 요청이 이런 작업인지는 Claude가 스스로 판단하므로 놓칠 수도 있습니다. 확실히 하려면 "kouetsu로"라고 이름을 붙이세요.

코드는 검토하지 않고, 소설·시·한 줄 답변에는 적용하지 않습니다.

어느 언어의 글에도 쓸 수 있습니다. 한국어·일본어·영어는 `references/`에 언어별 패턴 목록이 따로 있습니다. 그 밖의 언어에서는 첫 두 층과 모든 언어에 공통인 패턴 표(`SKILL.md`에 있음)가 그대로 적용되지만, 언어별 목록은 없습니다.

커밋 메시지, PR 설명, 장애 회고, 설계서·RFC, 절차와 지시문에는 `references/genres.md`에 장르별 점검표가 따로 있습니다. 커밋을 한 이유나 회고 후속 조치의 담당자처럼 그 장르의 독자가 찾는 내용을 적어 두었고, Claude는 그중 빠진 것이 없는지 확인합니다. 절차와 지시문은 사람이나 모델이 문장의 뜻을 되물을 수 없이 그대로 따라 하는 글입니다. 런북, 설치 단계, 오류 메시지, 도구 설명, 에이전트에게 주는 지시문이 여기에 듭니다. 이 점검표는 ASD-STE100(Simplified Technical English)에서 이 스킬에 맞는 규칙만 가져왔습니다. 한 단계에 동작 하나, 경고는 해당 단계 앞에 두기 같은 것들입니다. 저장소나 조직에 이미 쓰는 양식이 있으면 그 양식이 우선합니다.

## 설치

kouetsu는 스킬 하나를 담은 Claude 플러그인입니다. Claude Code와 Claude 앱에서 동작하고, 같은 `SKILL.md` 형식을 읽는 OpenAI의 Codex와 ChatGPT에도 같은 파일로 설치할 수 있습니다. Markdown과 JSON 파일, 아이콘 이미지로만 이루어져 있고, 코드를 실행하는 부분은 없습니다.

### Claude Code

Claude Code에서 다음 두 명령을 실행합니다.

```
/plugin marketplace add prentice7725/kouetsu
/plugin install kouetsu@prentice7725
```

업데이트하려면 `/plugin marketplace update prentice7725`를 실행하고 새 세션을 시작합니다.

설치하지 않고 로컬 사본으로 시험하려면, 클론한 폴더의 상위 폴더에서 `claude --plugin-dir ./kouetsu/plugins/kouetsu`를 실행합니다.

### Claude 앱

웹과 데스크톱 앱의 Claude를 말합니다. 스킬은 Free, Pro, Max, Team, Enterprise 요금제에서 쓸 수 있고, 코드 실행이 켜져 있어야 돕니다. 개인 요금제는 Settings > Capabilities에서 켭니다. Team과 Enterprise는 소유자가 조직 설정에서 켜고, 구성원이 플러그인을 추가할 수 있는지도 조직 설정이 정합니다. Plugins 메뉴가 보이지 않으면 소유자에게 문의하세요. 그다음 두 방법 중 하나로 플러그인을 추가합니다.

- Customize > Plugins > Add > Add marketplace에 `https://github.com/prentice7725/kouetsu`를 입력합니다. 앱이 이 저장소를 따라가므로 업데이트를 받습니다.
- GitHub에서 Code > Download ZIP으로 저장소를 받아, Customize > Plugins > Add > Upload plugin에서 올립니다. 앱은 그 사본을 보관하므로, 저장소가 바뀌면 새 ZIP을 다시 올려야 합니다.

메뉴 이름은 영어 화면 기준입니다.

### Codex

Codex는 이 저장소의 Claude 플러그인 파일을 그대로 읽습니다. 터미널에서 다음 두 명령을 실행합니다.

```
codex plugin marketplace add prentice7725/kouetsu
codex plugin add kouetsu@prentice7725
```

업데이트하려면 `codex plugin marketplace upgrade prentice7725`를 실행하고 새 세션을 시작합니다. Codex CLI 0.177에서 두 명령으로 설치되고, 스킬이 `kouetsu:kouetsu`로 목록에 오르는 것을 확인했습니다. Codex는 Claude가 아니지만 스킬의 절차는 모델에 기대지 않습니다. 별도 검토에서 스킬이 말하는 서브에이전트는 Codex에 있으면 그것을 쓰고, 없으면 붙여 넣을 검토 프롬프트를 건넵니다.

### ChatGPT

ChatGPT는 스킬을 ZIP 파일로 올려 받습니다. ZIP 안에 `SKILL.md`가 든 `kouetsu` 폴더 하나만 있도록 `plugins/kouetsu/skills/kouetsu` 폴더를 압축해, 사이드바의 Skills에서 올립니다(Add 또는 Create > Upload from your computer. OpenAI가 이 메뉴 이름을 바꾼 적이 있습니다). Business와 Enterprise 워크스페이스에서는 관리자가 스킬 업로드를 허용해야 합니다.

```
cd plugins/kouetsu/skills && zip -r kouetsu.zip kouetsu
```

ChatGPT는 올린 사본을 보관하므로, 저장소가 바뀌면 새 ZIP을 다시 올려야 합니다. 이 방법은 OpenAI 도움말을 따른 것이고 직접 시험하지는 않았습니다. ChatGPT가 명령을 실행할 수 없는 환경에서는 패턴을 눈으로 세므로 정확도가 떨어집니다.

### 스킬만 쓰기 (Claude Code)

Claude Code에서 플러그인 없이 스킬만 쓰려면 `plugins/kouetsu/skills/kouetsu` 폴더를 `~/.claude/skills/kouetsu`에 복사합니다. 업데이트하려면 다시 복사합니다.

### 파일

```
kouetsu/
├── .claude-plugin/
│   └── marketplace.json          # /plugin marketplace add가 플러그인을 찾게 한다
├── plugins/
│   └── kouetsu/                  # 플러그인으로 설치되는 것 전부
│       ├── .claude-plugin/
│       │   ├── plugin.json       # 플러그인 정보
│       │   └── icon.png
│       ├── skills/
│       │   └── kouetsu/
│       │       ├── SKILL.md      # 세 층과 작업별로 읽을 파일
│       │       └── references/
│       │           ├── ko.md     # 한국어 패턴
│       │           ├── ja.md     # 일본어 패턴
│       │           ├── en.md     # 영어 패턴
│       │           ├── genres.md # 장르별 점검표
│       │           ├── write.md # 새 글을 쓰는 순서
│       │           ├── revise.md # 있는 글을 다듬는 순서
│       │           ├── diagnose.md # 고치지 않고 진단하는 순서
│       │           ├── review.md # 별도 검토자에게 읽히는 법
│       │           ├── counting.md # 검색 도구로 패턴을 세는 법
│       │           └── sets.md   # 문서 묶음 교차 검수
│       ├── README.md             # 설치 절차 없는 짧은 플러그인 소개
│       └── LICENSE
├── README.md, README.ko.md, README.ja.md
└── LICENSE
```

`SKILL.md`는 토큰을 덜 쓰려고 영어로 썼습니다.

## 데이터

kouetsu는 커넥터를 추가하지 않고, 네트워크 요청을 하지 않습니다. 무엇이 어디서 도는지는 다음과 같습니다.

- 스킬은 Claude에게 주는 지시문입니다. Claude는 요청을 받은 세션 안에서 글을 읽습니다.
- 패턴을 셀 때 Claude는 원래 가진 검색 도구(Claude Code의 Grep 등)를 씁니다. 플러그인은 스크립트를 추가하지 않습니다.
- 긴 글의 별도 검토(쓰는 법 참고)는 Claude Code에서는 같은 세션 안의 서브에이전트로 돕니다. 서브에이전트를 띄울 수 없는 곳에서는 Claude가 글을 담은 프롬프트를 드리고, 새 대화에 붙여 넣을지는 사용자가 정합니다.

## 쓰는 법

### 쓰기

평소처럼 글을 부탁하면 됩니다. 예: "이 브랜치의 PR 설명을 써줘."

쓰기 전에 Claude는 받은 재료를 보고 다섯 가지에 답합니다. 누가 읽는지, 읽고 나서 무엇을 할 수 있어야 하는지, 요점이 무엇인지, 주장에 어떤 근거가 필요한지, 이 글이 무엇을 보태는지입니다. 재료로 답할 수 없는 빈 곳은 Claude가 나눠서 처리합니다.

- 선례나 통상의 관행으로 정할 수 있으면, Claude가 정하고, 이유를 적고, 사용자가 뒤집을 수 있게 Claude의 결정이라고 표시합니다.
- 사용자의 업무 규칙·비용·사람·방침에 달린 것이면 사용자에게 맡깁니다. 맡기는 방식은 글의 길이에 따라 다릅니다.

| | 긴 글 | 짧은 글 |
|---|---|---|
| 크기 | 문단·목록·표가 다섯 개 이상(코드 블록은 세지 않고, 긴 목록은 열 항목마다 하나로 셈)이거나, 제목 아래 소제목이 두 개 이상 | 그보다 작은 글 |
| 흔한 예 | 설계서, 사양서, 제안서, 기사 | 메시지, 메일, 커밋, 짧은 답변, 요약 |
| 사용자에게 달린 빈 곳 | 초안 전에 Claude가 묻습니다. 한 번에 한두 가지씩 | 묻지 않고 쓰되, 빈 곳마다 `[확인 필요: 무엇]`을 글의 언어로 남기고 누가 답할 수 있는지와 무엇이 막히는지를 적습니다. 영어 글이면 `[needs confirmation: what]`입니다 |
| 개요 | 초안 전에 보여 줍니다 | 없음 |
| 별도 검토 | 있음 (아래 참고) | 없음. 절차와 지시문은 예외 |

Claude는 장르가 아니라 블록 수로 정합니다. 그래서 네 문단짜리 보고서는 짧은 글이고, 여섯 문단짜리 커밋 메시지는 긴 글입니다. 런북이나 도구 설명처럼 사람이나 모델이 되묻지 못하고 그대로 따르는 절차와 지시문은 길이와 상관없이 별도 검토를 거칩니다. 잘못 읽으면 잘못된 행동으로 이어지기 때문입니다. 남이 쓴 긴 글을 다듬을 때는 고친 글을 한 회차 검토합니다.

질문에 답할 수 없거나 사실을 아는 작성자가 자리에 없으면 그렇다고 말하면 됩니다. 그러면 Claude는 긴 글도 짧은 글처럼 쓰고, 빈 곳마다 표시를 남기고, 묻지 않았다는 사실을 넘겨줄 때 밝힙니다. 크기 판단도 바꿀 수 있습니다. 짧은 글로 다루라거나, 질문이나 별도 검토를 건너뛰라거나, 짧은 글에도 검토를 돌리라고 하면 됩니다.

### 다듬기

기존 글을 kouetsu로 다듬어 달라고 하면 됩니다. 예: "이 보고서 kouetsu로 다듬어줘." Claude는 사실관계, 확신도, 문체(경어·종결어미)와 필자의 목소리를 지키고, 점검에 걸린 문장만 고칩니다. 원문에 없는 행위자·수치·출처를 채워 넣지 않습니다. 긴 글이면 사용자에게 묻고, 짧은 글이면 `[확인 필요: 무엇]`으로 표시합니다.

고친 뒤에는 원문과 고친 글에서 수치, 이름, 링크, 인용, 부정, 단서 표현을 뽑아 하나씩 남았는지 대조합니다. 패턴 하나를 지우다가 다른 패턴이 늘지 않았는지도 세고, 여러 번 다시 다듬지 않고 한 번에 끝냅니다. 넘겨줄 때는 되살린 항목과 그대로 둔 패턴을 알려 줍니다.

Google Docs, Notion, Confluence처럼 여럿이 함께 편집하는 문서는 커넥터가 허용하면 제안이나 댓글로 고친 내용을 돌려주고, 사용자가 원할 때만 본문을 덮어씁니다. 문서를 읽으려면 그 서비스의 커넥터가 있어야 하고, kouetsu가 커넥터를 추가하지는 않습니다.

### 진단

글을 kouetsu로 진단해 달라고 하면 됩니다. 예: "이 사양서 kouetsu로 진단해줘." Claude는 아무것도 고쳐 쓰지 않습니다. 문장에 번호(`[S1]`, `[S2]`, …)를 붙이고, 문제마다 태그를 달고, 층별로 보고하고, 결함 문장의 비율을 알려 줍니다.

| 태그 | 층 | 뜻 |
|---|---|---|
| `[blindspot]` | 내용 | 독자가 추측해야 하거나, 글이 독자에게 없는 지식을 전제한다 |
| `[inconsistent]` | 내용 | 글의 두 곳이 서로 다른 말을 한다 |
| `[misread]` | 내용 | 글이 독자에게 답을 주지만, 쓴 사람이 뜻한 답이 아니다 |
| `[actor]` | 명확성 | 누가 무엇을 하는지 문장이 감추고 있다 |
| `[vague]` | 명확성 | 어떤 말이나 숫자가 무엇을 가리키는지 독자가 알 수 없다 |
| `[empty]` | 명확성 | 지워도 잃는 것이 없다 |
| `[buried]` | 명확성 | 실패·위험·요청이 독자가 놓칠 자리에 있다 |
| `[pattern:이름]` | 표면 | 목록에 있는 상투 패턴이다 |

맹점을 찾을 때 Claude는 독자가 이 글에 가지고 올 질문을 5~10개 만들고, 글만 보고 하나씩 답해 봅니다. 그 전에 글의 요지와, 읽은 독자가 다음에 할 일을 자기 말로 다시 적습니다. 다시 적은 요지나 답이 틀렸다면 글이 잘못 읽힐 수 있다는 뜻인데, 틀렸는지는 의도를 아는 사람만 판단할 수 있습니다. 그래서 Claude는 이것을 보여 드리고 어느 것이 틀렸는지 묻고, 해당 문장에 `[misread]`를 답니다.

줄인 예입니다. 입력:

> 로그인 흐름에 대한 개선 작업이 진행되었습니다. 이는 단순한 버그 수정이 아니라 패러다임의 전환입니다. 일부 테스트에서 이슈가 있었으나 전반적으로 양호해 보입니다.

진단:

> 내용: 요점과 근거가 없습니다. 무엇이 바뀌었는지, 머지해도 되는지를 말하지 않습니다.
> [S1] `[actor]` `[pattern:명사화]` 누가 로그인 흐름의 무엇을 바꿨나?
> [S2] `[empty]` `[pattern:부정-대비]`
> [S3] `[buried]` `[vague]` 어느 테스트가 실패했고, 그것이 머지를 막나?
> 결함 문장: 3개 중 3개.

### 긴 글의 별도 검토

쓴 사람은 자기 글의 모순을 놓치고, 이미 알고 있어서 글에서 빠진 것도 보지 못합니다. 그래서 긴 글이면 두 번째 독자가 완성된 글을 점검합니다. 두 번째 독자는 글과, 대상 독자를 설명한 한 줄만 받습니다. 그리고 `[inconsistent]`와 `[blindspot]`, 자기 말로 다시 적은 요지, 독자 질문에 대한 답을 보고합니다.

Claude는 다시 적은 요지와 답을 자기가 뜻한 내용과 대조해, 어긋난 답의 근거가 된 문장에 `[misread]`를 답니다. 독자가 결국 뜻을 맞혔더라도 "이 문장만 보면 반대로 읽힌다"고 보고한 문장도 여기에 들어갑니다. 독자가 맞는 사실에서 끌어낸 평가(예: "대응이 늦었다")는 오독이 아니며, 글이 답해야 할 질문으로 다룹니다. 그다음 검토에서 나온 것을 모두 고칩니다. 다듬기와 마찬가지로 사실과 문체를 지키고 전후를 대조하며, 내용을 보탤 때는 사용자가 준 자료에 있는 것만 씁니다.

- Claude Code에서는 Claude가 두 번째 독자를 서브에이전트로 돌립니다.
- 서브에이전트를 띄울 수 없는 곳에서는(환경에 따라 다릅니다) Claude가 새 대화에 붙여 넣을 프롬프트를 드리고, 사용자가 결과를 가져옵니다. 새 대화에서는 플러그인 파일을 열 수 없으므로, 프롬프트에는 파일 경로가 아니라 독자에게 필요한 규칙 본문이 들어갑니다.

고친 뒤에는 이전 판을 보지 않은 새 독자가 고친 글을 다시 점검합니다. 한 회차마다 글을 한 번 더 읽고 보고서를 쓰는 만큼의 비용이 듭니다. 고쳐 쓰기로 고칠 것이 남지 않거나 세 회차를 돌면 멈추고, 마지막 회차에서 남은 것을 알려 드립니다. 이미 고친 자리를 다음 회차가 또 지적하면, 그 문장을 한 번 더 손보지 않고 사실에서 출발해 새로 씁니다. 이미 `[확인 필요: 무엇]`으로 표시한 빈칸은 답할 수 있는 사람만 채울 수 있으므로, 이것 때문에 회차를 더 돌리지 않습니다. 이런 빈칸은 회차가 끝나기를 기다리지 않고 사용자에게 가져옵니다. 별도 검토를 하지 못했으면 Claude가 글을 넘길 때 그렇게 밝힙니다.

### 문서 묶음 교차 검수

여러 문서를 함께 점검해 달라고 하면 됩니다. 예: "이 폴더 문서들이 서로 맞는지 kouetsu로 교차 검수해줘." 원문과 번역본을 지정해도 됩니다. 문서 하나하나는 모든 점검을 통과해도 옆 문서와 다른 말을 할 수 있고, 그러면 독자는 어느 쪽을 따라야 할지 모릅니다.

1. Claude는 문서마다 상태(승인, 초안, 폐기)와 적용 범위(단계, 릴리스)를 문서에 적힌 대로 적어 둡니다. 어느 문서가 어떤 사실의 기준인지가 묶음 안에 적혀 있으면 그것을 따르고, 적혀 있지 않은 부분만 묻습니다. 예를 들어 동작은 사양서, 번역은 원문이 기준입니다. 답을 받기 전에는 어느 쪽 편도 들지 않습니다.
2. 문서마다 용어, 수치, 식별자, 상태, 결정, 담당자, 링크를 위치와 함께 적어 둡니다. 수치에는 무엇을, 무엇당, 어떤 조건에서 잰 값인지도 함께 적습니다. 기계적으로 뽑을 수 있는 항목은 `grep`, `diff` 같은 명령으로 모읍니다.
3. 항목별로 문서를 대조해, 어긋난 곳마다 모든 위치와 값을 적어 보고합니다. 같은 것인데 값이나 이름이 다른 경우, 같은 이름이 다른 것을 가리키는 경우, 한 문서는 지원 중단이라는데 다른 문서는 쓰라고 하는 경우, 깨진 링크와 앵커, 빠진 내용이 대상입니다. 번역본은 부정과 조건을 문장 단위로도 읽습니다. 뜻이 뒤집혀도 수치와 식별자는 그대로 남기 때문입니다. 문서의 적용 단계가 다르거나 수치가 서로 다른 것을 잰 값이어서 생긴 차이는 불일치가 아닙니다. 두 값이 같아야 하는지 알 수 없으면 두 값을 모두 보고하고 묻습니다. 불일치로 보지 않은 차이는 지적 사항 뒤에 따로 적어, 그 판단을 확인할 수 있게 합니다.

보고서는 문서들이 어디서 어긋나는지를 말할 뿐, 어느 쪽이 맞는지는 판정하지 않습니다. 개수는 항목 종류별로 알려 드리고, 읽은 문서 수와 대조한 항목 수를 따로 적습니다. 고쳐 달라고 하면 기준과 다른 문서를 고치고, 한 항목을 모든 문서에서 한 번에 고칩니다.

### 패턴 세기

모델은 눈으로 세면 자주 틀립니다. 그래서 Claude는 패턴, 굵은 글씨, 제목을 검색 도구로 하나씩 셉니다. Claude Code에서는 Grep, Claude 앱에서는 코드 실행 환경의 `grep` 같은 도구입니다. 코드, 인용, 패턴을 예로 든 부분은 세지 않고, 장르가 요구하는 형식처럼 패턴마다 적힌 예외도 뺍니다. 긴 글은 전체 개수보다 어디에 몰려 있는지를 봅니다. 많이 나왔다는 것은 살펴볼 이유이지 판정이 아닙니다.

## 항상 적용하려면

스킬은 Claude가 글을 쓰거나 검토하는 작업이라고 판단할 때만 불려 옵니다. Claude Code의 작업 보고처럼 매번 나오는 글에도 적용하려면, 모델이 항상 읽는 곳에 핵심 규칙을 적어 둡니다. Claude Code에서는 `CLAUDE.md`, Claude 앱에서는 프로젝트 지침, Codex에서는 `AGENTS.md`입니다.

```markdown
## Writing
- Put the conclusion, result, or request in the first sentence.
- Name the actor when it is not already clear from context. Replace pointers and labels coined during the work with real names.
- Separate what was verified from what was not.
- Delete sentences that carry no information.
```

규칙이 영어여도 어느 언어의 출력에든 적용됩니다. 번역해서 적어도 됩니다.

## 한계

- 이 점검은 하한선입니다. 통과했다고 좋은 글이 되지는 않습니다.
- 표면 패턴만 지우면 알아보기 어려운 슬롭이 될 뿐입니다. 내용과 명확성을 먼저 고칩니다.
- 글을 책임지는 것은 내보내는 사람입니다. 스킬은 그 사람이 판단할 지점을 보여 줄 뿐, 판단을 대신하지 않습니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 보세요.

## 참고한 글

- [Why AI slop is hard to read](https://zonderlabs.com/slop) (Zonder Labs): 명확성의 세 가지 결함
- [No AI Slop: A Manifesto](https://www.slopmanifesto.com/) (AIE Code Summit 2026): 책임과 검토 비용
- [How we use AI without making AI slop](https://ahrefs.com/blog/how-we-use-ai-without-making-ai-slop/) (Ahrefs): 쓰기 전에 정할 다섯 가지
- [I'm becoming AI blind](https://cymerys.com/w/im-becoming-ai-blind) (cymerys): 독자가 글을 건너뛰게 되는 과정
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing): 징후는 문제를 가리킬 뿐 문제 자체가 아니라는 관점
- [doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) (Anthropic): 맥락 없는 독자로 문서를 시험하는 방법
- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/), [asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (Dustin Yuchen Teng): 독자가 되물을 수 없는 글을 위한 규칙
- 장르별 점검표: [How to Write a Git Commit Message](https://cbea.ms/git-commit/) (Chris Beams), [Conventional Commits 1.0.0](https://www.conventionalcommits.org/), [Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) (Google Engineering Practices), [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/) (Google SRE 책 15장), [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) (Malte Ubl)
- 한국어 패턴: 국립국어원 「쉬운 공공언어 쓰기 길잡이」(2014)와 「한눈에 알아보는 공공언어 바로 쓰기」(2022), [「영한 번역에 나타난 번역투 문장」](https://www.korean.go.kr/nkview/nklife/2012_1/22_0105.pdf) (김순영, 《새국어생활》 2012), [Korean Localization Style Guide](https://download.microsoft.com/download/5/b/6/5b62389f-4e3b-4c77-bc18-94efba2fa7bb/kor-kor-StyleGuide.pdf) (Microsoft), [내용 작성 가이드](https://developers.kakao.com/docs/latest/ko/documentation-guideline/document-content-open) (Kakao Developers), [기술 문서 작성 원칙](https://tech.kakaoenterprise.com/110) (카카오엔터프라이즈), [im-not-ai](https://github.com/epoko77-ai/im-not-ai) (epoko77-ai), 이수열·이오덕·김정선의 책(요약을 통해)
- 일본어 패턴: [「公用文作成の考え方」](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93650001_02.pdf) (文化審議会, 2022), [「敬語の指針」](https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_6/pdf/keigo_tousin.pdf) (文化審議会, 2007), [textlint-ja](https://github.com/textlint-ja) 규칙([ja-no-redundant-expression](https://github.com/textlint-ja/textlint-rule-ja-no-redundant-expression), [ja-no-weak-phrase](https://github.com/textlint-ja/textlint-rule-ja-no-weak-phrase) 등), [textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing), 혼다 가쓰이치 『日本語の作文技術』(요약을 통해)
