# Track A 期中研究

從這個資料夾啟動課程環境中的 Jupyter，開啟 Topic10_Transfer_Learning_MVTecAD_1119_Track_A.ipynb，依序 Run All。使用原專案 pyproject.toml 和 uv.lock 的套件環境。資料預設在 D:/cise2181-starter/Datasets/mvtec_ad。跨機器重跑時設定 MVTEC_ROOT。程式會使用既有切分，依指定資料位置重建影像路徑。首次執行需備有 torchvision 的 ImageNet ResNet-18 權重。

在 Windows PowerShell，切換到本資料夾後執行

    & 'D:/cise2181-starter/.venv/Scripts/python.exe' -m jupyterlab Topic10_Transfer_Learning_MVTecAD_1119_Track_A.ipynb

固定 split seed 42，訓練 seeds 0、1、2。每類固定比較十個條件，含四種訓練策略與六種單獨增強。無增強微調組同時是兩項比較的對照。每一組先依驗證 loss 選 epoch，再用驗證良品決定門檻。全部固定比較一併報告。results/summary.csv 是每類別、每個條件跨三個 seeds 的平均和樣本標準差，results/all_runs.csv 是原始逐次結果。errors 圖固定採用無增強微調的 seed 0，僅列出真的誤判，最多各三例。crop 圖使用訓練遮罩。

報告中的同一批 held-out 曾用於課堂實驗。模型設定來自既有課堂流程，沒有另外收集獨立測試集。四頁 PDF 是研究稿，繳交前請填入正確的團隊與作者資訊。

