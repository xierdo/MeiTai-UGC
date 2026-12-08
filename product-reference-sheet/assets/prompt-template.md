# 通用综合参考图 Prompt 模板

使用前填充方括号；删除不适用字段，不保留虚构信息。优先用输入真实图像裁切/合成保留包装文字和商标。模板不是最终视频 Prompt。

```text
Create ONE product consistency reference sheet for AI video generation, using the supplied real product photos as the primary reference.

Product identity: [brand, SKU, confirmed capacity, packaging version].
Source hierarchy: [authoritative real photo references; secondary references; conflicting references to exclude].
Canvas: square 1:1, target 4096 × 4096 if supported, pure white #FFFFFF background, realistic neutral commercial product photography, independent non-overlapping panels, no marketing design.

Largest panel: complete front view, faithfully preserve [silhouette, packaging artwork, label placement, colors, material, closure]. Do not invent or rewrite packaging text.
Secondary views: [side/back or other verified angles], preserve true thickness, shape and label placement.
Mechanical detail: [verified closed/open/locked/unlocked states, nozzle or opening, stem and cap details]. Show only physically plausible states.
Scale reference: [real adult hand holding the product as in the provided reference], preserve relative scale, realistic fingers and grip, no face.
Contents and dispensing: [confirmed color, opacity, sheen, viscosity, texture, outlet and action]. If dispensing is not evidenced, omit or explicitly designate it as illustrative outside the image.
Layout: [adapted non-equal layout and module selection]. Keep the main product complete and largest. Minimal short English module labels only if needed. Different panels depict the same SKU, not a product bundle.

Negative constraints: no brand or packaging redesign, no mixed packaging versions, no altered proportions, no invented text, no extra bottles inside a panel, no impossible dispenser motion, no incorrect contents, no unverified material characteristics, no foam by default, no ingredient props, no promotional claims, no before/after hair, no face, no lifestyle setting, no watermark.
```

交付前按照质检清单核对图像。若精确标签无法通过生成方式保留，改用实际照片的无变形合成，或向用户披露文字偏差并建议补充高分辨率母图。不要把参考图格子、模块文字或多视图直接复制为视频画面。
