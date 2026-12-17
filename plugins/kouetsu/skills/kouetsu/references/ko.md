# Korean patterns

Not a banned-word list. Fix these when they repeat, and only after fixing the cause (content and clarity). A search finds candidates; read each hit in context before you count it, and drop hits that fall under an exception. Korean verbs fuse with their endings, so a search lists every conjugated syllable (지|진|질|집|져|졌), not only the stem.

## Sentences and words

- **Translationese nominalization**: "~에 대한 ~의 수행", "~를 통해 ~가 이루어진다", "~함으로써" → rewrite with a subject and a verb. "분석을 진행했다" → "분석했다". Search: `(을|를) (수행|진행|실시)(하|했|합|한|해|할)|(진행|수행|실시)(되|된|될|됐|됩|돼)|이루어(지|진|질|집|져|졌)`. Exception: the noun is the real object (`회의를 진행합니다` for a host, `임무를 수행했다`). "~를 통해" and "~에 대해" alone are ordinary Korean, and native writers use them more than machine text does; flag them only when they repeat in consecutive sentences.
- **Translated particles "~에 있어서" and "~에 의해"**: "보안에 있어서 중요한 점은" → "보안에서 중요한 점은"; "관리자에 의해 승인되었다" → "관리자가 승인했다". Search: `에 ?있어(서|서는|서도|서의)?( |,)|함에 있어|하는 데 있어|에 ?의(해|한|하여|해서)`. Exception: place (`회의실에 있어서 전화를 못 받았다`) and statute citations (`제3조에 의하여`).
- **Abstract subjects that "show" or "bring"**: "이 결과는 ~를 보여 준다", "~를 시사한다", "~을 가져왔다" give a concept the role of an actor and hide who concluded what. Name the actor and the result. Search: `(말해|보여) ?(준|주|줍|줬)|시사(하|한|할|합|해|했)|(을|를) 가져(오|온|올|옵|와|왔|다준)`. Exception: a figure or table that literally shows data (`그림 2는 지연 시간을 보여 준다`), people as subjects, and "가져오다" in its literal sense of fetching (`설정 파일을 가져옵니다`).
- **Double passives**: "~되어지다", "~보여지다", "~불려지다" → single passive or active ("~되다", "~보이다"). Search: `(되어|보여|불려|잊혀|쓰여|나뉘어|잡혀|읽혀|찢겨)(지|진|질|집|져|졌)`. Exception: "모아지다" is accepted.
- **"-시키다" where "-하다" is meant**: "기능을 소개시켜 드립니다" → "기능을 소개합니다". Check the meaning before you swap the ending: "재전송 기능을 소개시켰습니다" usually means "도입했습니다", and keeping "소개" keeps the wrong word. Search: `(소개|교육|연결|설치|입력|접목|환기|주입|접수|배포)시(키|켜|켰|킨|킬|킵)`. Exception: a real causative, where someone makes another party do it (`외부 기관에 보내 교육시켰다`).
- **Filler "있다" and "~고 있다" on states**: "개선 중에 있습니다" → "개선하고 있습니다"; "세 단계를 포함하고 있다" → "세 단계를 포함한다". Search: `중에 있|관계에 있|(포함|의미|보유|위치|존재|해당)하고 있|필요로 ?하고 있`. Exception: a real ongoing action (`회의 중에 있었던 일`, `배포를 구성하고 있다` while it runs).
- **Formal noun and obligation padding**: "~하는 것이다", "~라는 점", "~할 필요가 있다" → state the action directly ("검토할 필요가 있습니다" → "검토해야 합니다" or "검토합니다"). Search: `필요가 있|라는 점`. Exception: "~것이다" is common in native prose; flag it only when it closes consecutive sentences.
- **Double negatives**: "확인하지 않을 수 없다", "가능성이 없지 않다" make the reader undo two negations. State it positively, with the condition if there is one. Search: `지 않을 수 없|없지 않|않은 것은 아(니|닙)|아닌 것은 아(니|닙)|아닐 수 없`. Exception: a question that checks a negative (`오류가 없지 않은지 확인합니다`).
- **Vague scope and quantity**: "로그 등을 확인", "기타 설정", "특정 조건에서", "많은 요청" leave the reader to guess what is included or how many. List the items or give the number. Search: ` 등(의|을|이|은|에|으로|과|에서)? |기타 |특정 |대량의|많은 `. Exception: "등" meaning the back, an example list where the rest really is open, and a number given nearby.
- **Long sentences**: a sentence that chains three or more clauses with "~하고", "~하며", "~인데" makes the reader hold the first half. Split it. Do not join short sentences into long ones to vary the rhythm. Search: `[^.]{120,}` finds sentences of 120 characters or more. A decimal point ("0.8%") ends a sentence for this search, so read long sentences that contain numbers. A long sentence is a reason to read it again, not a finding; lists of names, code, and links run long legitimately.

## Tone and framing

- **Compulsive pronouns and repeated subjects**: "그/그녀", or repeating the same subject or "그것은" in consecutive sentences → omit when the actor is already clear from the previous sentence; if "그것은" points to something ambiguous, replace it with the actual noun instead. Name the actor again only when it changes or responsibility would otherwise blur. This mostly affects text translated or summarized from English; native prose uses "그는" more freely.
- **Overused "~할 수 있습니다"**: if it is an already verified fact rather than a possibility or unverified proposal, state it directly in the document's register (e.g., "~합니다", "~해요"). Exception: a capability the reader has (`포인트를 받을 수 있어요`), which UX writing guides recommend.
- **Hedged endings**: "~라고 할 수 있습니다", "~것으로 보입니다" → assert if sure; otherwise say what is uncertain. Search: `라고 할 수 있|것으로 보입니다|것으로 보인다|것으로 판단됩니다|것으로 판단된다`.
- **Empty modifiers**: "다양한", "효과적인", "체계적인", "혁신적인", "핵심적인" → say what and how, or delete. Search: `다양한|다양하게|효과적인|효과적으로|체계적인|체계적으로|혁신적인|핵심적인`.
- **Translated metaphors**: "~라는 렌즈로 보면", "~개의 축으로 정리된다", "~라는 토대 위에서" → name the actual criterion, grouping, or condition, or delete if the source states none.
- **Signposting**: "~에 대해 살펴보겠습니다", "정리하면 다음과 같습니다", "결론적으로" → delete and go straight to the content. Search: `살펴보겠습니다|알아보겠습니다|정리하면|결론적으로`.
- **Sentence-initial connector chains**: "또한", "따라서", "즉", "나아가" opening consecutive sentences → let sentence order carry the logic, or merge. Search: `(^|\. )(또한|따라서|즉|나아가|더불어),? `.
- **Negative parallelism**: "단순한 X가 아니라 Y입니다", "X를 넘어 Y로" → state Y. Search: `단순한|가 아니라|이 아니라|를 넘어|을 넘어`. Exception: a real contrast the reader needs (`v1이 아니라 v2 API를 쓰세요`).
- **Stiff 한문투**: "득하다", "기하여", "필히", "금번", "상기 내용", "요망", "송부" make the reader translate before reading. Use the everyday word ("받다", "반드시", "이번", "위 내용", "보내다"). Search: ` 득(하|한|할|해|했)|기하여|기하기|필히|익일|금번|상기 (내용|사항|일정)|요망|지득|송부|에 다름 아(니|닙)|(을|를) 요(한다|합니다|하는)`. Exception: a 공문 convention the organization requires (`만전을 기하여`), and "주의를 요함" on a safety label.
- **Object honorifics**: "주문하신 커피 나오셨습니다", "사이즈는 톨이세요?" honor the thing, not the person. Honor the person only. Search: `나오셨습니다|나오셨어요|이세요\?|이실까요`. Exception: a person as the subject (`부장님이 나오셨습니다`).

## Punctuation, register, and vocabulary

- **Commas after connective endings**: "~하며,", "~하고,", "~인데," in every clause → drop commas that only mimic English pause rhythm; keep them only to prevent misreading in long clauses. Search: `며,|고,|는데,|인데,`.
- **Redundant English parentheticals (with loanword guard)**: "성능(Performance)", "확장성(Scalability)" → keep English only for actual identifiers, APIs, or terms readers search in English. Keep everyday technical loanwords ("파이프라인", "리뷰", "컴포넌트", "디플로이") rather than replacing them with stiff Sino-Korean words. Exception: the first mention of a term the reader will meet in English (`인공 지능(AI)`), which public-writing guides require.
- **Overused noun-ending report style**: lines cut off with "~함", "~임" lose the actor and the relations between items. If the reader lacks context, write full sentences. Exception: 개조식 that the genre or organization requires (공문, 보고서 양식, 회의록, table cells) is not a pattern, and neither is the closing "끝." of a 공문; fix only the lines where the relation between items is lost. Also avoid "~할 것", "~바람" toward readers outside the organization: they read as orders. Search: `(조치|확인|검토|협조|개선|보완|참석) (요망|바람|필요)|할 것\.`.
- **Particle chains and double particles**: "~의 ~의 ~", "~에로의", "~으로부터의", or stacked "~에서의 ~의" → unpack with a verb. Search: `에로의|로부터의|에서의 |에의 |과의 |와의 `.
- **Missing spaces between words**: "원본크기와최종표시크기", "세 카드의정확한맵" make the reader find the word boundaries before reading. The clear case is a particle or an ending followed directly by the next word ("와최종", "의정확한"), or a word joined to a number that starts the next phrase ("오크32×32 프레임", "최대3개"). Put the spaces back and change nothing else in the sentence. This is an error, not a habit, so fix every clear case, not only repeated ones. Search: `[^[:space:][:punct:]0-9A-Za-z·…“”‘’「」『』，、。×–—→]{8,}` finds runs of eight or more Korean characters with no space, and `[^[:space:][:punct:]0-9A-Za-z·…“”‘’「」『』，、。×–—→][0-9]` finds a Korean character directly before a digit. Some search tools read `[:punct:]` as ASCII punctuation only, so both patterns also list the common non-ASCII marks (가운뎃점, 줄임표, 낫표, curly quotes, dashes). A hit next to a mark they do not list ("±3") is not a finding. A hit is a reason to read, not a finding: a loanword with its particle runs long legitimately ("워크스페이스에서는"). Exception: a compound noun or technical term that Korean spelling allows to be written joined ("검수방법", "국제연합"), "제" before a number ("제3조"), and names ("코로나19"). When one document writes the same compound both joined and spaced, use the form it uses more. A single misspaced word ("할수 있다") is a spell checker's job, not this list's.
- **Register drift**: do not mix "~합니다", "~해요", and "~이다" in one document, and preserve the author's register during revision.

## Sources

The items above paraphrase these; none is quoted. The repository README lists where to find each one.

- 국립국어원, 「쉬운 공공언어 쓰기 길잡이」 (2014) and 「한눈에 알아보는 공공언어 바로 쓰기」 (2022), read through excerpts
- 행정안전부, 「행정업무운영 편람」 (2025), read through excerpts
- 김순영, 「영한 번역에 나타난 번역투 문장」, 《새국어생활》 22(1) (2012)
- Microsoft, Korean Localization Style Guide
- Kakao Developers, 「내용 작성 가이드」, and 카카오엔터프라이즈 기술 문서 작성 원칙
- im-not-ai (epoko77-ai): only the items about reader cost, and its measurements of what native writers use more than machine text. Its rules that join sentences to look human are not used.
- 이수열 『우리말 바로 쓰기』, 이오덕 『우리글 바로쓰기』, 김정선 『내 문장이 그렇게 이상한가요?』: read through tables of contents and summaries
