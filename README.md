# MeiTai UGC — Thai TikTok UGC Creative v1.4

An AI agent skill for Thai TikTok Shop haircare and beauty UGC: creative strategy, localized Thai dialogue, product-reference fidelity, video prompts and quality checks.

面向泰国 TikTok Shop 洗护、美妆短视频的独立 Agent Skill。核心指令简洁，详细规则按需读取；不依赖网络、API Key 或第三方 Python 库。不是视频生成器或自动投放系统。

## 使用
将完整 `thai-tiktok-ugc-creative/` 文件夹放入当前 Codex 环境可识别的 skills 目录。保留目录结构；具体路径以客户端版本及工作区配置为准。可以先在 Codex 中要求读取该文件夹的 SKILL.md 并按其工作，再配置持久技能发现。没有执行自动安装脚本。

示例请求：
- 使用 thai-tiktok-ugc-creative，基于我提供的产品图写 3 条 15–20 秒泰国 UGC 脚本，英文指令、泰语对白、中文翻译，每条不超过 2500 字符。
- 使用 thai-tiktok-ugc-creative，审核这条脚本的泰语自然度、物理可执行性及产品一致性，尽量保留原剧情。
- 使用 thai-tiktok-ugc-creative，把这条参考广告拆解为功能模块，再生成两条符合当前产品事实的变体。

## 字符校验
在技能目录运行：`python scripts/check_prompt.py examples/beauty-store-28s.txt --max 2500`。
默认 Unicode 码点，同时输出 UTF-16 单元与 UTF-8 字节。若目标平台按 UTF-16 或字节限制，分别加 `--unit utf16` 或 `--unit bytes`。不自动去除空格、换行或 BOM；请确保校验的文件与最终粘贴内容相同。平台计数仍须实际验证。

## 版本说明
v1.0 采用独立实现：借鉴四次销售、先 brief 再脚本、认知阶段、爆款结构与创意变量控制；增加泰语对白、参考图分工、发质锁定、剪辑逻辑、字符校验和真实广告审核。营销来源记录于 references/marketing.md。产品库、真实投放数据、参考图片为外部资产；示例不代表真实门店销售或已验证效果。未安装进用户账户，也未实际调用视频生成或投放系统；泰语未做母语者录音审核。

## v1.1
增强现有Skill：双层跨类目钩子、10–20秒节奏、45分内部筛选、分阶段3×1×2测试、动作与状态连续性、15000字符硬上限、先讨论后完整脚本。保留原有真实性与合规规则。未进行视频生成、泰语录音或投放验证。

## v1.2
通用 UGC Skill 默认按完整视频时长输出一份独立 Prompt，镜头数量动态适配；移除固定10秒分段、每段镜头上限及第10秒断句要求。Muse 专属规则仅由对应模型专属 Skill 管理，不混入通用工作流。保留产品事实、状态连续性、泰语自然语速和15000字符硬上限。

## v1.3
独立可复制英文视频Prompt，短泰语对白内置并逐句复查，所有泰文附中文翻译；长泰语旁白单独输出ElevenLabs配音稿，画面不生成讲话嘴型。保留完整时长、状态连续性、真实产品和15000字符硬上限。未做真实录音或视频测试。

## v1.4
转化型洗护使用视频默认必须完成使用前→使用中→使用后的视觉叙事。先分配结果时长，保留同人、同发长/发量、可比光线机位及合理时间跳跃，删除冗余展示；纯ASMR/产品/素材组件/非使用剧情为明确例外。AI演绎不充当功效证据，事实性结果须真实依据。维持通用完整时间轴及v1.3口播交付规则，未改Muse专属Skill。本次基于用户反馈和脚本结构复盘，尚未检查实际生成成片或投放验证。