# 可复用记录模板

## 项目 brief
market / platform / sku / product_facts_verified / evidence_paths / reference_video / owned_assets / duration / model / model_limits / deliverable / approval_required
缺失项写 unknown，不能以同类商品代填。

## 参考视频分析
| 起止秒 | 景别/机位 | 人物动作/表情 | 商品状态 | 音频/文字 | 营销作用 | 证据来源/观察置信度 | 可借鉴/需舍弃 |
逐镜记录。对可见事实、听到的内容、推测、未核实数据作区分。不得把播放量或点赞量当成交证据。

## 原创新方案
| 创意ID | 人群/场景 | 首2秒钩子 | 单一购买理由 | 可信证据 | 差异变量 | 制作难度 | 素材来源 |
每批先做多角度探索（如痛点、情景、质地、ASMR），再对表现较好的方向进行单变量验证。

## 镜头执行表
| 时间 | 景别与动作 | 商品/人物状态 | 素材ID或待生成 | 音频与当地语言 | 连续性/验收 |
总时长连续无空档。每个短镜头优先一个主要动作。关键帧另标 frame_id、timestamp、start/end、表情、手位、商品锚点、独立图像提示词。

## 素材索引 CSV 字段
asset_id,sku,market,kind,action,state,duration_sec,aspect_ratio,local_path,cloud_path,rights,evidence_type,quality_status,version,notes
路径与授权实际核实；AI资产标记 synthetic，不能冒充真实证据。用户自己的表格/路径可映射，不强行改名或搬迁。

## 投流反馈 CSV 字段
creative_id,sku,market,platform,angle,hook,asset_ids,version,date,spend,currency,impressions,clicks,product_clicks,orders,attributed_gmv,roi,contribution_profit,contribution_margin,attribution_scope,window,notes
ROI=同一归因窗口归因GMV/广告花费；无花费或缺数据留空。贡献利润按实际收入减商品、平台/佣金、广告、物流、退款/COD拒收等可归属变动成本（避免重复扣减）；未知不估算为零。利润率分母与业务确认的收入口径一致。不同平台/窗口不直接混比。低样本仅作为方向性观察，不宣称爆款。按素材归因和制作成本决定保留、改钩子、改商品页或暂停，预算/自动投放不由 Skill 擅自执行。
