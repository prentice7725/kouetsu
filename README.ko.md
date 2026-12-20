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

업데이트하려면 `codex plugin marketplace upgrade prentice7725`를 실행하고 새 세션을 시작합니다. Codex CLI 0.177에서 두 명령으로 설치되고, 스킬이 `kouetsu:kouetsu`로 목록에 오르는 것을 확인했습니다. Codex는 Claude가 아니지만 스킬의 절차는 모델에 기대지 않습니다.

### ChatGPT

ChatGPT는 스킬을 ZIP 파일로 올려 받습니다. ZIP 안에 `SKILL.md`가 든 `kouetsu` 폴더 하나만 있도록 `plugins/kouetsu/skills/kouetsu` 폴더를 압축해, 사이드바의 Skills에서 올립니다(Add 또는 Create > Upload from your computer. OpenAI가 이 메뉴 이름을 바꾼 적이 있습니다). Business와 Enterprise 워크스페이스에서는 관리자가 스킬 업로드를 허용해야 합니다.

```
cd plugins/kouetsu/skills && zip -r kouetsu.zip kouetsu
```

문서 묶음 교차 검수도 쓰려면 `kouetsu-sets` 폴더를 같은 방법으로 따로 올립니다. ChatGPT는 올린 사본을 보관하므로, 저장소가 바뀌면 새 ZIP을 다시 올려야 합니다. 이 방법은 OpenAI 도움말을 따른 것이고 직접 시험하지는 않았습니다. ChatGPT가 명령을 실행할 수 없는 환경에서는 패턴을 눈으로 세므로 정확도가 떨어집니다.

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
│       │   ├── kouetsu/
│       │   │   ├── SKILL.md      # 세 층, 다듬기와 진단 규칙
│       │   │   └── references/
│       │   │       ├── ko.md     # 한국어 패턴
│       │   │       ├── ja.md     # 일본어 패턴
│       │   │       └── en.md     # 영어 패턴
│       │   └── kouetsu-sets/
│       │       └── SKILL.md      # 문서 묶음 교차 검수 (따로 불리는 스킬)
│       ├── README.md             # 설치 절차 없는 짧은 플러그인 소개
│       └── LICENSE
├── README.md, README.ko.md, README.ja.md
└── LICENSE
```

`SKILL.md`는 토큰을 덜 쓰려고 영어로 썼습니다.

## 데이터

kouetsu는 커넥터를 추가하지 않고, 네트워크 요청을 하지 않습니다. 무엇이 어디서 도는지는 다음과 같습니다.

- 스킬은 Claude에게 주는 지시문입니다. Claude는 요청을 받은 세션 안에서 글을 읽습니다.
- 패턴을 찾을 때 Claude는 원래 가진 검색 도구(Claude Code의 Grep 등)를 씁니다. 플러그인은 스크립트를 추가하지 않습니다.

## 쓰는 법

### 쓰기

평소처럼 글을 부탁하면 됩니다. 예: "이 브랜치의 PR 설명을 써줘."

이 스킬은 쓰는 방식이 아니라 점검입니다. 글은 그 종류의 관례대로 씁니다. 사내 공지라면 제목 줄, 인사, 맺음말, 미리 저장하라는 당부를 둡니다. 그 뒤에 세 층을 점검합니다. 관례가 사실을 대신하지는 않습니다. 다시 알리겠다는 약속은 재료에 있을 때만 넣습니다.

쓰기 전에 Claude는 받은 재료를 보고 다섯 가지에 답합니다. 누가 읽는지, 읽고 나서 무엇을 할 수 있어야 하는지, 요점이 무엇인지, 주장에 어떤 근거가 필요한지, 이 글이 무엇을 보태는지입니다.

재료로 답할 수 없는 빈 곳은 그럴듯한 예나 수치로 채우지 않습니다. 독자가 그것 없이는 움직일 수 없는 빈 곳에만 `[확인 필요: 무엇]`을 글 안에 남깁니다. 시작 시각이 없는 점검 공지가 그런 경우입니다. 그 밖에 물을 것은 글에 넣지 않고 답에서 묻습니다. 표시가 많으면 글을 그대로 쓸 수 없게 되기 때문입니다. 표시와 질문마다 누가 답할 수 있는지와 그때까지 무엇이 막히는지를 적습니다. 영어 글이면 표시는 `[needs confirmation: what]`입니다.

### 다듬기

기존 글을 kouetsu로 다듬어 달라고 하면 됩니다. 예: "이 보고서 kouetsu로 다듬어줘." Claude는 원문이 말한 것을 지킵니다. 사실, 수치, 부정, 확신도, 약속입니다. 말하는 방식은 독자에게 이득이 될 때 바꿉니다. 소제목으로 나누고, 항목을 목록으로 만들고, 순서를 바꾸고, 내용 없는 문장을 지우고, 독자가 모를 용어에는 뜻을 몇 마디 덧붙입니다. 원문에 없는 행위자·수치·출처·원인·전망·평가·약속은 채워 넣지 않고 답에서 작성자에게 묻습니다. 독자가 그것 없이는 움직일 수 없을 때만 글 안에 `[확인 필요: 무엇]`으로 표시합니다.

고친 뒤에는 원문과 견줘 수치, 이름, 식별자, 인용, 부정, 단서 표현이 하나씩 남았는지 확인합니다. 여러 번 다시 다듬지 않고 한 번에 끝냅니다. 요점이나 근거가 아예 없는 글이면 문장을 다듬기 전에 그렇다고 먼저 말합니다.

### 진단

글을 고치지 말고 봐 달라고 하면 됩니다. 예: "이 사양서 kouetsu로 진단해줘." Claude는 아무것도 고쳐 쓰지 않고, 독자가 가장 큰 비용을 치르는 문제부터 몇 가지를 보고합니다. 문제마다 어디에 있는지, 독자가 무엇을 알 수 없거나 잘못 알게 되는지, 어떻게 고치면 되는지를 적습니다.

- 원인 하나는 한 번만 적습니다. 한 문장에 묻힌 실패, 모호한 말, 상투 표현이 함께 있어도 지적은 하나입니다.
- 상투 패턴은 반복되거나 무언가를 가릴 때만 언급합니다.
- 독자가 물을 텐데 글이 답하지 않는 것을 찾습니다.
- 글만 읽어도 가려지는 것은 어느 쪽이 틀렸는지 말합니다. 표 하나가 앞뒤 표와 다른 경우가 그렇습니다. 작성자에게는 글만으로 정할 수 없는 것만 묻습니다.
- 작성자가 할 일을 바꾸지 않는 지적은 덧붙이지 않습니다.
- 고칠 만한 문제가 없으면 없다고 말합니다.

줄인 예입니다. 입력:

> 로그인 흐름에 대한 개선 작업이 진행되었습니다. 이는 단순한 버그 수정이 아니라 패러다임의 전환입니다. 일부 테스트에서 이슈가 있었으나 전반적으로 양호해 보입니다.

진단:

> 1. 머지해도 되는지 알 수 없습니다. "일부 테스트에서 이슈"가 어느 테스트의 어떤 실패인지, 그것이 머지를 막는지 적어야 합니다.
> 2. 무엇이 바뀌었는지가 없습니다. 첫 문장을 누가 로그인 흐름의 무엇을 바꿨는지로 바꾸면 둘째 문장은 지워도 됩니다.

1.x는 문장마다 번호와 태그를 붙여 층별로 보고했습니다. 2.0에서 뺐습니다. 보고서가 길어져 정작 고칠 문제가 묻혔기 때문입니다.

### 문서 묶음 교차 검수

같은 플러그인에 든 다른 스킬 `kouetsu-sets`가 맡습니다. 여러 문서를 서로 대조해 달라고 할 때만 불립니다. 예: "이 폴더 문서들이 서로 맞는지 교차 검수해줘." 원문과 번역본을 지정해도 됩니다. 문서 하나하나는 잘 읽혀도 옆 문서와 다른 말을 할 수 있고, 그러면 독자는 어느 쪽을 따라야 할지 모릅니다.

1. Claude는 문서마다 상태(승인, 초안, 폐기)와 적용 범위(단계, 릴리스)를 문서에 적힌 대로 적어 둡니다. 어느 문서가 어떤 사실의 기준인지가 묶음 안에 적혀 있으면 그것을 따르고, 적혀 있지 않은 부분만 묻습니다. 답을 받기 전에는 어느 쪽 편도 들지 않습니다.
2. 문서마다 용어, 수치, 식별자, 상태, 결정, 담당자, 링크를 위치와 함께 적어 둡니다. 수치에는 무엇을, 무엇당, 어떤 조건에서 잰 값인지도 함께 적습니다.
3. 항목별로 문서를 대조해, 어긋난 곳마다 모든 위치와 값을 적어 보고합니다. 번역본은 부정과 조건을 문장 단위로도 읽습니다. 뜻이 뒤집혀도 수치와 식별자는 그대로 남기 때문입니다. 적용 단계가 다르거나 서로 다른 것을 잰 값이어서 생긴 차이는 불일치로 보지 않습니다.

보고서는 문서들이 어디서 어긋나는지를 말할 뿐, 어느 쪽이 맞는지는 판정하지 않습니다. 고쳐 달라고 하면 기준과 다른 문서를 고치고, 한 항목을 모든 문서에서 한 번에 고칩니다.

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
- 한국어 패턴: 국립국어원 「쉬운 공공언어 쓰기 길잡이」(2014)와 「한눈에 알아보는 공공언어 바로 쓰기」(2022), [「영한 번역에 나타난 번역투 문장」](https://www.korean.go.kr/nkview/nklife/2012_1/22_0105.pdf) (김순영, 《새국어생활》 2012), [Korean Localization Style Guide](https://download.microsoft.com/download/5/b/6/5b62389f-4e3b-4c77-bc18-94efba2fa7bb/kor-kor-StyleGuide.pdf) (Microsoft), [내용 작성 가이드](https://developers.kakao.com/docs/latest/ko/documentation-guideline/document-content-open) (Kakao Developers), [기술 문서 작성 원칙](https://tech.kakaoenterprise.com/110) (카카오엔터프라이즈), [im-not-ai](https://github.com/epoko77-ai/im-not-ai) (epoko77-ai), 이수열·이오덕·김정선의 책(요약을 통해)
- 일본어 패턴: [「公用文作成の考え方」](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93650001_02.pdf) (文化審議会, 2022), [「敬語の指針」](https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_6/pdf/keigo_tousin.pdf) (文化審議会, 2007), [textlint-ja](https://github.com/textlint-ja) 규칙([ja-no-redundant-expression](https://github.com/textlint-ja/textlint-rule-ja-no-redundant-expression), [ja-no-weak-phrase](https://github.com/textlint-ja/textlint-rule-ja-no-weak-phrase) 등), [textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing), 혼다 가쓰이치 『日本語の作文技術』(요약을 통해)
