# AF假阳性的机制图谱

公开仓库：<https://github.com/LXN1017/ppg-af-false-alert-atlas>

## 项目定位

本项目研究可穿戴光电容积描记（photoplethysmography, PPG）房颤（atrial fibrillation, AF）筛查的假阳性为何发生。项目不以再次提高单一分类指标为主要目标，而是建立一条可检验的证据链：

> 假阳性来源 → PPG/ACC/ECG可观察表型 → 模型错误路径 → 报警事件 → 可干预环节。

重点比较五类常见来源：房性早搏（PAC）/室性早搏（PVC）、运动、心动过速、低灌注及疑似佩戴不稳，并同时审计信号处理、概率校准和标签错误。一个假阳性事件可以具有多个共同原因，不强行分配唯一标签。

## 核心科学问题

1. 不同队列和场景中，AF假阳性分别由哪些节律、运动、生理和采集因素解释？
2. 这些因素通过哪些脉搏间期、脉搏缺失、幅值、形态、频谱、加速度耦合和信号质量路径误导模型？
3. 模型是因真正的AF样不规则性而出错，还是依赖了运动、低幅值、设备或个体身份等捷径？
4. 预设负控制和反事实扰动能否区分机制关联与偶然相关？
5. 质量门控、节律混淆识别、个体化阈值或拒判机制能否在保持AF事件灵敏度的同时降低每日假报警负担？

## 项目文件

- `RESEARCH_PROTOCOL_CN.md`：完整研究方案
- `docs/ERROR_TAXONOMY.md`：假阳性分层词典和判定规则
- `docs/NEGATIVE_CONTROL_MATRIX.md`：负控制与反事实实验矩阵
- `docs/TERMINOLOGY_LEDGER.md`：项目统一术语表
- `config/protocol.yaml`：预注册式配置草案
- `data/README.md`：数据接入、真值和防泄漏要求
- `manuscript_bspc/`：按 *Biomedical Signal Processing and Control* 方法/模型论文逻辑重构的 Elsevier LaTeX 稿件
- `scripts/make_bspc_figures.py`：仅从核验结果表生成论文图的 Python 流程
- `results_templates/`：机制归因、降警和稳健性结果表接口
- `results/README.md`：真实分析输出的统计与来源数据要求
- `CODE_RELEASE_CHECKLIST.md`：公开 GitHub 前必须补齐的模型、统计、环境与归档项目

## 当前状态

项目骨架、预分析方案、BSPC 稿件和 Python 图件流程已公开，但尚未产生新的模型结果、机制结论或临床结论。量化图在结果表缺失时只显示“等待核验结果”，不会生成模拟数值。下一步应先完成E/F盘数据资产的实时审计，特别是Pulsewatch下载完整性、原始PPG/ACC可用性、ECG标签来源以及受试者和时间轴覆盖。
