# 术语表

| 规范术语 | 首次定义/英文 | 禁止混用或说明 |
|---|---|---|
| 光电容积描记 | photoplethysmography (PPG) | 不与摄像头rPPG/iPPG混用 |
| 房颤 | atrial fibrillation (AF) | PPG为筛查，ECG为确认真值 |
| 假阳性报警事件 | false-positive alert episode | 区别于单个假阳性窗口 |
| 房性早搏 | premature atrial contraction (PAC) | 以同步ECG确认 |
| 室性早搏 | premature ventricular contraction (PVC) | 以同步ECG确认 |
| 脉搏缺失 | pulse deficit | ECG搏动无可检测PPG脉搏；不是泛指低幅值 |
| 低灌注候选 | candidate low-perfusion state | 无ABP/灌注证据时不得直接称低灌注 |
| 疑似佩戴不稳表型 | candidate wear-instability phenotype | 无松紧操控或接触传感时不得称“佩戴松动已证实” |
| 运动伪影 | motion artefact | 与生理性运动诱发心率变化区分 |
| 信号质量门控 | signal-quality gating | 必须同时报告覆盖率和AF损失 |
| 拒判 | abstention | 不等同阴性预测 |
| 负控制 | negative control | 破坏候选机制但保留主要混杂结构的对照 |
| 反事实扰动 | counterfactual perturbation | 需验证变换保真度，不等同真实生理干预 |
| 错误路径图谱 | error-pathway atlas | 允许多标签、未解释事件和不确定性 |
| 事件级表征 | event-level representation | 由连续窗口合并后的报警事件建模，不把窗口当独立样本 |
| 机制归因模型 | mechanism-attribution model | 输出非互斥概率；不是唯一病因诊断器 |
| 机制感知降警策略 | mechanism-aware mitigation policy | 必须在固定AF事件灵敏度下比较并报告覆盖率与AF损失 |
| 反事实响应 | counterfactual response | 冻结AF模型对成对变换的响应；不能单独证明生理因果 |
| 固定灵敏度工作点 | fixed-sensitivity operating point | 仅在训练/验证集选阈值，测试集不得重新匹配 |
