# BSPC 稿件说明

## 定位

该版本按 *Biomedical Signal Processing and Control* 的方法/模型论文逻辑重构：
核心不是再次报告一个窗口分类器，而是提出事件级、多标签的 AF 假报警机制归因模型，
用负控制和反事实扰动检验候选错误路径，并在固定 AF 事件灵敏度下评价机制感知降警策略。

## 当前证据边界

- 仓库内尚无经过核验的实验结果；正文红色 `Pending` 均需由真实分析替换。
- `fig1_framework` 是方法框架图。
- `fig2_attribution`、`fig3_mitigation`、`fig4_robustness` 当前是无合成数值的版式预览。
- PPG 只承担 AF 筛查；ECG 是节律确认真值。
- 低幅值不能单独证明低灌注；无接触/松紧证据不能确认佩戴松动。

## GitHub 挂接

`main.tex` 顶部的 `\codeurl` 是唯一代码链接入口，现已指向
`https://github.com/LXN1017/ppg-af-false-alert-atlas`。投稿前仍需加入版本化 release、
归档 DOI、论文对应 commit，以及完整的模型训练和统计分析代码。

## 生成图件

在项目根目录运行：

```powershell
.\.venv\Scripts\python.exe .\scripts\make_bspc_figures.py --output-dir .\manuscript_bspc --results-dir .\results
```

量化结果必须按 `results_templates/` 的列名写入 `results/`。空表或缺失表只会生成
“AWAITING VERIFIED RESULT FILE”版式，不会生成演示数据。每幅图导出 SVG、PDF、
600 dpi TIFF 和 300 dpi PNG。

## 编译

在该目录依次运行 `pdflatex main.tex`、`bibtex main`、`pdflatex main.tex` 两次。
Elsevier Editorial Manager 最终源文件通常需要平铺上传，因此稿件、参考文献和图件
均放在同一目录。
