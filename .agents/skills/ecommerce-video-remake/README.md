# Ecommerce Video Remake v1.0

面向印尼、泰国 TikTok Shop / Shopee 的原创短视频复拍、素材原子化与混剪工作流。它是对参考视频营销机制的重构，不是下载、换脸、去水印或原样搬运工具。

## 使用
本目录位于 Codex 项目级 .agents/skills 下。克隆仓库后在项目目录启动 Codex，输入：

    $ecommerce-video-remake 分析 reference.mp4，使用我自己的商品图和实拍素材，做3条10秒印尼语UGC。先给创意和4张关键帧方案，确认后再给完整Prompt。

也可以将整个 ecommerce-video-remake 目录复制到用户级 ~/.agents/skills/ 下，在新会话调用。Windows 可用 PowerShell 的 $HOME 定位用户目录。

本地工具：Python 3（标准库）、FFmpeg、ffprobe；可选使用已有的图像/视频生成会员或人工拍摄。没有新增付费 API、MCP、订阅或充值要求；生成会员自己的额度及价格规则仍适用。未确认的 API 不调用。

## 文件
- SKILL.md：主工作流与硬约束。
- references/production.md：关键帧、素材库、模型适配、混剪及验收。
- references/templates.md：项目、素材、创意和投流记录模板。
- scripts/video_tools.py：本地视频取证与左右对照工具（不联网）。

## 方法来源
独立重写，参考公开项目 https://github.com/10291124jcjc-dotcom/guiji-renoise-remake 的参考视频拆解、独立人物/商品参考和对照验收思路；不引入其付费服务或复制其代码。也可与本仓库原有泰国创意 Skill 配合，互不覆盖。
