# 通用双图参考 Prompt 模板

使用前填写方括号并删除不适用项。两张图分别生成，不是同一画布上的两张图。真实照片优先；精确标签可用无变形合成。以下为图片生成指令，不是视频 Prompt。

## 图 A：Product Appearance & Structure Reference

```text
Create ONE square 1:1 reference image A, target 2048 x 2048 if supported, pure white background, neutral realistic product photography. 
Identity: [brand, SKU, capacity, current packaging version]. Source priority: [current real front/back/side photographs; supplemental images; excluded conflicts].
Show three full product views side by side: FRONT / SIDE / BACK, with consistent physical scale and aligned bases. Front and back receive sufficient width; side preserves actual depth, shoulders and contours. All three views show the normal CLOSED / LOCKED state if supported by the actual package. No exposed unlocked stem in ordinary display views when the real locked pump hides it. Preserve actual body shape, color, material, label artwork and text, closure geometry. Do not redraw or mix packaging versions. Omit removable promotional tags unless requested. No hands, liquid samples, open pump, marketing elements, foam or lifestyle scenery.
```

## 图 B：Product Interaction & Texture Reference

```text
Create ONE separate square 1:1 reference image B, target 2048 x 2048 if supported, pure white background, neutral realistic macro photography, four independent panels when applicable.
Identity and source priority: [same SKU and exact packaging version as image A, original photos].
HAND SCALE: adult hand naturally grips the complete product at the true relative scale, no face, normal closed/locked state.
PUMP STRUCTURE: compare actual locked and unlocked close-ups side by side. Preserve [nozzle, collar, actual stem color and material, relative dimensions]. The locked state hides the stem only if supported by the real product. The unlocked state exposes the real stem.
TEXTURE: separate small sample of [verified color, opacity, sheen, texture] on a neutral white surface. Do not mistake liquid coating an extracted dip tube for a free-flowing liquid column. No foam, no invented particles.
DISPENSING: depict a finger pressing the unlocked pump downward partway, with the real stem color and geometry unchanged and its exposed length reduced, product exiting the actual nozzle into a receiving palm or container. Match the texture panel. If actual dispensing footage/photos are unavailable, identify this as illustrative outside the image, or omit if evidence is insufficient.
Use minimal English module titles. No packaging redesign, impossible mechanics, mixed versions, extraneous props or marketing. For non-pump packaging, adapt opening and dispensing panels to verified structure.
```

## 使用与交付

静物、旋转、结尾定帧优先 A；开合及出液优先 B（必要时补 A）；手持、UGC 使用按需 A+B。遵守模型输入限制，明确不同格子是同一 SKU 的不同视图/状态，不复制参考图排版到视频。逐模块及跨图质检，优先局部修复，报告真实像素及推断项。若精确标签无法保留，优先实际照片合成，披露偏差。

## V1.2 生成与合成约束（适用于以上两个模板）

图 A：优先实拍抠图及高清同版标签合成，保留真实像素，禁止重绘不可辨认小字。若只能生成，先单独制作 A 的一张方形画布，并说明标签准确性局限。图 B：单独制作一张方形画布，仅展示交互四模块；不同时生成 A。两次生成分别进行，不在一个画布内并排放置 A 和 B。目标原生 2K 或以上，工具不支持则报告原生尺寸。不得先横版拼图再裁切、过度锐化或超分后宣称原生 2K。100% 检查包装及物理锚点，优先局部真实素材修复。
