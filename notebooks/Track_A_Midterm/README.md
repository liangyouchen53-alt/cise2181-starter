# Track A 期中研究｜用 CNN 辨識工業瑕疵

本研究使用 MVTec AD 的磁磚（tile）、電晶體（transistor）和牙刷（toothbrush）影像，訓練 ResNet-18 判斷產品是良品還是瑕疵品。以下指令使用 Windows PowerShell。

## 1. 開啟正式 notebook

在目前這台電腦，開啟 PowerShell，貼上以下兩行。第一行切到研究資料夾，第二行用課程的 Python 環境啟動 JupyterLab。

~~~powershell
cd 'D:\cise2181-starter\notebooks\Track_A_Midterm'
& '..\..\.venv\Scripts\python.exe' -m jupyterlab 'Topic10_Transfer_Learning_MVTecAD_Midterm_Track_A.ipynb'
~~~

如果已經從專案根目錄開啟 JupyterLab，在左側依序點開 **notebooks → Track_A_Midterm → Topic10_Transfer_Learning_MVTecAD_Midterm_Track_A.ipynb**。只想看現有結果，可以直接打開同一層的 PDF 或下表中的 CSV。

## 2. 在新電腦建立環境

1. 準備 Python 套件管理工具 uv，以及本專案的程式與鎖定檔。進入含有根目錄 README、pyproject.toml 和 uv.lock 的 cise2181-starter 資料夾。
2. 在專案根目錄執行下列指令，建立 Python 3.12 環境並依鎖定版本安裝套件。第一次下載套件及 ImageNet 預訓練權重需要網路。
3. 準備 MVTec AD。資料根目錄的下一層應該直接看到 tile、transistor 和 toothbrush。每個類別需要 test/good、test 下的各瑕疵類型，以及 ground_truth 下的對應遮罩。

~~~powershell
uv sync --locked --python 3.12
~~~

若資料集放在其他位置，在**同一個 PowerShell 視窗**設定 MVTEC_ROOT 再啟動 Jupyter。將範例路徑換成實際資料位置。若使用原機預設位置 D:\cise2181-starter\Datasets\mvtec_ad，可省略第一行。以下指令從專案根目錄執行。

~~~powershell
$env:MVTEC_ROOT = 'E:\datasets\mvtec_ad'
cd '.\notebooks\Track_A_Midterm'
& '..\..\.venv\Scripts\python.exe' -m jupyterlab 'Topic10_Transfer_Learning_MVTecAD_Midterm_Track_A.ipynb'
~~~

## 3. 從頭重跑 90 次實驗

1. 開啟正式 notebook，確認設定格為 QUICK_MODE = False，訓練 seeds 為 0、1、2。
2. 如需保留目前的輸出，先複製整個 results 資料夾。重新執行會更新同名結果檔。
3. 在 JupyterLab 選 **Kernel → Restart Kernel and Run All Cells**。第一節會顯示 Python 路徑、PyTorch 版本與使用的裝置。若顯示 CPU，仍可執行，但訓練較慢。
4. 等最後一節 Grad-CAM 完成。到 results/all_runs.csv 檢查是否有 **90 筆資料列**（不含欄名），即 3 個產品 × 10 個條件 × 3 個 seeds。報告 PDF 是獨立文件，更新實驗後需另行核對報告內的數字。

## 4. 實驗如何比較

- **切分**：官方 test 影像先以 seed 42 依瑕疵類型分層，約一半留給最終評估（held-out）。再從開發半邊取約 20% 作驗證，其餘訓練。重跑時沿用 results/splits 的切分。
- **對照組**：先在無增強條件下比較從頭訓練、凍結骨幹、整體微調、骨幹與分類頭使用不同學習率。接著固定整體微調，每次只加入水平翻轉、直角旋轉、色彩抖動、模糊、裁切或隨機擦除其中一種。
- **早停與門檻**：輸入 224 × 224、batch size 16、最多 30 epochs、早停 patience 6。以驗證 loss 選 checkpoint，以驗證良品分數設定分類門檻，目標驗證誤報率為 5% 以下。先前課堂實驗曾用過相同的 held-out 影像。
- **結果解讀**：AUROC 衡量排序能力。Recall@5%FPR 是在 held-out ROC 上，誤報率不超過 5% 時的最高召回率。混淆矩陣則使用驗證集預先選好的門檻，因此實際 held-out 誤報率可能高於 5%。

## 5. 去哪裡找結果

| 想看什麼 | 本資料夾內的位置 |
|---|---|
| 四頁 IEEE 雙欄正式報告 | Track_A_IEEE.pdf |
| IEEE 報告可編輯產生腳本（含作者／學號／隊名欄位） | build_track_a_ieee_pdf.py |
| Notebook 匯出 PDF | Topic10_Transfer_Learning_MVTecAD_Midterm_Track_A.pdf |
| 各類別、各條件的三個 seeds 平均及樣本標準差 | results/summary.csv |
| 每次訓練的 AUROC、召回率、門檻與混淆矩陣 | results/all_runs.csv |
| 資料切分、訓練 seeds、超參數、增強設定與軟體版本 | results/config.json、results/environment.json |
| 每張影像屬於 train、val 或 heldout | results/splits/ 下的三份 CSV |
| 裁切造成標籤失真的例子 | results/crop_類別.png，例如 results/crop_transistor.png |
| 漏判與誤報的原圖、遮罩、Grad-CAM 與個案分數 | results/errors_類別.png、results/error_cases_類別.csv |

錯誤分析圖使用無增強微調組的 seed 0，各類別最多列出三個真正漏判（FN）和三個真正誤報（FP）。整體效能請使用 summary.csv 的三個 seeds 統計。

## 6. 補上作者資訊並重產 IEEE PDF

開啟 `build_track_a_ieee_pdf.py`，在檔案頂部填入 `AUTHOR_NAME`、`STUDENT_ID`、`TEAM_NAME` 後，在 `notebooks/Track_A_Midterm` 資料夾執行下列 PowerShell 指令即可重新產生 `Track_A_IEEE.pdf`：

~~~powershell
uv run --with reportlab -- python build_track_a_ieee_pdf.py
~~~
