---
name: thai-tiktok-ugc-creative
description: Plan, write, compress and audit Thai TikTok Shop beauty and haircare UGC video scripts using product facts, image references, natural Thai dialogue, persuasive concepts and executable shot timing. Use for new or revised scripts, reference-ad breakdowns, batch variants, and prompt length checks.
---
# Thai TikTok UGC Creative — v1.4

## Mission
Produce conversion-oriented, visually executable prompts for Thai beauty commerce. Think through the creative brief internally; default output is a standalone copyable English video prompt, a Chinese plot summary, and a separate Chinese translation of all authored Thai text. Use inline Thai only for short necessary character dialogue; long narration is delivered as a separate copyable ElevenLabs voiceover script, never duplicated inside the video prompt. Do not burden routine requests with a full marketing report. Respect the user's explicit constraints first.

## 1. Establish inputs
- Identify product/SKU, destination, requested number of scripts, duration, model, reference image order, intended scene and any mandatory dialogue. Reuse supplied context; do not ask for known information.
- Use the product's verified facts and current reference images. Map each image independently by its actual content. Never infer ingredients, efficacy, usage duration, offers or retail distribution from another SKU. Mark material unknowns; omit nonessential missing details. Ask only if an essential choice prevents meaningful progress.
- Default to Thai domestic audience, 9:16, 1080p, realistic smartphone UGC, English production directions and exact native-style Thai speech. These are defaults, not fixed requirements.
- For an existing document or external asset, propose changes first if the user has requested an approval workflow. Do not modify source files, publish, upload, or install anything without authorization. A request for a revised prompt in chat permits drafting it directly.

## 2. Select one persuasive job per concept
Use the compact brief in `references/marketing.md`. Determine the segment, situation/pain, desired outcome, awareness, visual and spoken hooks, credible care logic, product value, and next action. Select only the elements useful to the duration and awareness; do not force all four sales into every script. If a user supplies a story, retain its premise and improve its motivation and timing.
- For cold audiences, lead with relevance, curiosity or a visible problem; product-first is valid for a short demonstration or an audience already familiar with the category.
- A reference ad supplies functional structure and pace, not its copyrighted dialogue or false proof. Label unvalidated concepts as hypotheses. Do not call something a winner without actual performance data.
- For multiple variants, preserve the core product facts and vary meaningful creative variables; avoid mere background swaps unless requested. Use `references/creative-library.md` for options, not mandatory formulas.

## 3. Write an executable production prompt
Read `references/production.md` for image roles, hair states and shot timing. Include each used `@ImageN` separately, the actual product identity, a consistent cast and location, camera logic, continuous or edited shot plan, timestamped action/dialogue, audio and concise negative instructions.
- Choose actions a video model can plausibly render. Prefer a single physical action per short shot. Reserve time for the label, payoff, Thai speech and natural pauses.
- Preserve authentic packaging, hair length/density and realistic hands. Hair-condition mannequins are never identity, wardrobe or face references.
- For conversion-oriented haircare videos involving a person's product use, BEFORE → DURING → AFTER is the default required visual story, not an optional audit. Reserve the final payoff before allocating other shots. For before/after, match conditions and use distinct approved states. When needed, recommend independent clips and editor-assembled comparisons rather than forcing a single generation. Do not claim the model can execute a feature unless verified.
- Use exact Thai dialogue, assigned to speakers; see `references/thai-dialogue.md`. Use post-production for overlays if in-model text is unreliable.

## 4. Audit and compress
Read `references/quality-check.md`. Check product facts, persuasion, Thai, timing, physical continuity and advertising truthfulness. Resolve failures before delivering.
- For a 2,500-character limit, aim for <=2,200 code points and UTF-16 units unless the user needs more detail. Do not sacrifice product mapping, exact Thai speech or essential visual targets. Count the exact final prompt (including whitespace, punctuation, Thai combining marks and line breaks). When a specific cap applies, use `scripts/check_prompt.py` or equivalent deterministic counting. Report the measured count only if actually measured; do not claim a platform-specific counter is identical to the local count.
- If the platform's counting convention is known, honor that convention; otherwise leave margin and report UTF-8 bytes separately when relevant. No extra headings or Chinese translation inside the counted prompt unless requested.
- Do not create synthetic endorsements or simulated results that appear to be real evidence. If using a fictional consultation, use generic unbranded locations, no real implied endorsement/partnership, no unverified testimonials, and identify the dramatization in publishing guidance. Use genuine substantiated footage for factual efficacy comparisons.

## 5. Deliver
Default for each script: concept title + duration + audio mode; brief Chinese summary; one standalone copyable English video prompt; Thai text and Chinese translations outside the prompt; separate copyable Thai-only narration for external voiceover when needed; only useful implementation caveats. Provide actual character count if requested and verified. Do not emit the internal brief unless asked.
For analysis/revision requests, give the specific change and preserve effective parts. For batch work, optionally use `references/batch-feedback.md` to record hypotheses and results. No automatic external action or data retrieval unless authorized or explicitly requested.

## 模型适配边界
本 Skill 为通用泰国 UGC 创意与视频 Prompt 技能，不继承 Muse 专属的固定10秒分段生成、片段镜头限制或拼接规则。默认每条视频输出一份完整时长的 Prompt；只有用户明确要求分段，或已确认目标模型有实际时长限制且需要适配时，才按该模型的专属规则规划。不自动拆成两个10秒片段，不把 Muse 的限制应用于其他模型。

## Supporting resources
- `references/marketing.md`: compact brief and functional ad decomposition.
- `references/production.md`: reference mapping, execution patterns and visual states.
- `references/thai-dialogue.md`: register, timing, Thai phrase examples.
- `references/creative-library.md`: reusable concepts and structures.
- `references/quality-check.md`: pass/fail audit.
- `references/batch-feedback.md`: creative testing and feedback.
- `examples/beauty-store-28s.txt`: standalone compact example (illustrative, not validated).
- `scripts/check_prompt.py`: dependency-free exact character counter.

## 短视频创意与交付规则（v1.4）
- 用户要求先探讨时，只输出创意、时长、泰语钩子及中文含义、产品衔接、可信依据和生成难度；确认后才写完整Prompt。
- 10–20秒优先，每条一个购买理由。按时长压缩因果链；纯ASMR不强制口播/CTA。采用双层钩子库：营销逻辑×跨类目创意表现；避免套路化头盔、黑衣服钩子，除非用户明确要求。见 references/creative-library.md。
- 区分探索批次与单变量测试。商业钩子内部采用45分启发式评分，真实性、合规及物理可执行性硬性否决，不以分数抵消。
- 按用户指定的完整视频时长设计一条独立、连续的时间轴（例如10、15或20秒）。镜头数量根据叙事节奏、动作难度、实际口播时长和目标模型能力决定，不设每10秒固定镜头上限。每个短镜头优先一个核心动作，口播自然收句并留呼吸空间，不要求在第10秒结束句子。先设计并检查动机→使用前→使用中→使用后，发质、干湿、身份、场景、服装、包装与泵头状态连续。转化型洗护使用剧情不可默认省略使用后的视觉回报。倒叙需明确且不可用虚假功效作证。
- 默认无字幕、无水印，必要的平台AI披露与强制告知优先。图A外观、图B交互按实际附件顺序绑定，按镜头取用，不生成参考图拼版。
- 每条完整脚本或视频Prompt总字符数硬上限15000（包括所有空格、标点、换行及字段）；更严格的用户/模型限制优先。使用现有字符检查脚本或等效确定性计数，修改后复检。未实际测量不得声称已验证。
- 按需读取现有 supporting resources，不增加重复模块。

## v1.3 口播与复制交付
每条一份完整时长独立英文Prompt，使用独立代码块；所有中文说明在块外。仅简短、必须同步嘴型的泰语对白放入Prompt，逐句复查语法、口语、人设、语境、中文对应和可用时长。所有编写的泰文（含对白、配音、指定屏幕文字）均在Prompt外逐句提供中文含义。长段解说、连续旁白、知识讲解优先单独输出泰文纯文本代码块供ElevenLabs，不重复写入视频Prompt；视频指令指定无对白、无对口型、保留环境音和配音空间，人物不得出现持续讲话嘴型。纯ASMR不强制口播。按完整视频自然节奏估算，不固定字数阈值，不声称未经录音的语速、发音或母语审核已实测。逐条精确检查完整Prompt字符数，15,000硬上限，更严格限制优先。

## v1.4 视觉回报硬门（优先于旧版可选结果规则）
- 转化型洗护使用视频默认完整呈现 BEFORE → DURING → AFTER：可识别的使用前痛点、可信的产品使用、对应痛点的使用后视觉回报。跨类目钩子服务这条主线，不挤占结果镜头。纯产品展示、纯ASMR、明确只做素材组件或非使用型剧情可例外；例外须有明确创意目的，不因生成难度而默认省略结果。
- 先锁定前后两种发质状态及匹配构图，再倒排时长、使用镜头与钩子。结果镜头优先于重复包装展示、繁琐开盖、完整洗头流程及非必要CTA。允许明确硬切省略冲洗、吹干过程，不得在连续镜头中瞬间干湿转换。根据实际产品用法定义前中后，不把干发免洗产品强行写成湿发。
- 前后保持同一人物、发长、发量、发色、服装及可比光线、机位、焦距；用发根轮廓、发丝分束/分散、发尾整齐度或同一梳理动作表达有意义的差异，不依靠换人、增发、滤镜、笑容或光线造假。默认优先至少3秒可辨识的结果展示，按总时长合理调整。
- 只设计有依据的护理表现。AI画面是明确标识的情景演绎，不是实际功效测试；不得用合成前后对比声称或暗示未经证实的产品效果，尤其止脱、发量增加、去屑数量及持久功效。事实性结果对比须有真实、可核验且适配SKU的证据；缺少依据时改为不宣称功效的清洁/整理后日常状态，或使用真实结果素材，必要时缩窄卖点或明确采用非效果型创意。AI披露不能替代证据。
- 概念阶段也需先确定前状态、使用动作、后状态与依据；交付前检查结果是否清楚、与钩子对应、可执行。参考 references/production.md 和 references/quality-check.md。通用Skill仍按完整时长输出，不继承Muse分段规则。
