# Batch and testing (optional)

Use only when user requests batch planning, spreadsheet fields or performance iteration. Avoid making routine script generation burdensome.

Suggested minimal record: creative_id, SKU, segment, awareness_hypothesis, format, hook, care_logic, CTA, variant_group, changed_variables, asset_ids, generator, duration, prompt_chars, QA_status, date, impressions, 2s/6s view rate (or platform equivalents), CTR, CVR, spend, orders, GMV, ROAS/ROI definition, notes.

Treat variants as hypotheses. If data exists, compare at similar traffic, placement, price, spend and time window where practical. Distinguish attribution and organic/paid performance; report missing denominators and sample size. Never infer winners from creative opinion alone. No universal KPI thresholds; use observed baseline and product economics.

For a new batch: reuse validated audience, product logic and structural blocks; vary one or two meaningful creative inputs. A practical heuristic, adapted from the reviewed source: 0–1 new unvalidated creative variables = conservative, 2 = moderate, 3+ = exploratory. This is performance uncertainty, not legal safety. Without a validated baseline, mark all as exploratory instead of falsely labeling them proven. No fixed allocation unless the user chooses one. After enough comparable data, refine the brief and atom library based on observed behavior.

## 探索与3×1×2裂变
探索阶段测试不同创意结构、人群和场景，不能称为严格A/B。获得可比数据后，锁定有效正文、角色、场景、声音、价格、长度与CTA，先测试3种钩子，再对优胜钩子测试2种CTA。完整矩阵6种组合，分阶段执行可减少无谓生成，不强制全部生产。原子素材须匹配人物与状态，开头结尾自然接续。曝光看可用留存、完播、收藏/分享，带货看商品点击、加购、订单、CVR、GMV与明确定义的ROI/ROAS，不以播放量单独认定胜出。
可选标签：asset_job、awareness_stage、story_archetype、hook_mechanism、attention_format、proof_type(verified_pack/real_demo/verified_metric/illustrative/none)、cta_style、presenter_mode、variable_tested、variant_group。初始30/50/20探索/优质裂变/人物场景为可选规划假设，无验证数据不称优质或固定配额。
