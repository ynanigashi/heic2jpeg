# HEIC to JPEG Converter

HEIC/HEIF ファイルを JPEG に変換する Python スクリプトです。

## 特長
- 高品質 JPEG（品質95）
- 変換後の JPEG は元ファイルと同じフォルダへ保存
- 同名 JPEG があれば上書き
- GUI 選択にも対応

## 使い方

### ドラッグ＆ドロップ（推奨）
`run_converter.bat` のアイコンに HEIC/HEIF ファイルをドロップすると、自動で変換し同じフォルダに `.jpg` を作成します（複数同時可、上書きあり）。

### ダイアログで選択
`run_converter.bat` をダブルクリック → ファイル選択ダイアログで HEIC/HEIF を選ぶと変換します。

### PowerShell で使う場合
`run_converter.ps1` はダブルクリックで起動してください（アイコンドロップは不可）。または PowerShell から:
```powershell
.\run_converter.ps1           # ダイアログ経由
.\run_converter.ps1 file.heic # 引数経由（複数指定可）
```

### 直接 Python で実行
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python heic2jpeg.py            # ダイアログ経由
python heic2jpeg.py input.heic # 引数経由（複数指定可）
```

## ファイル構成
```
heic2jpeg/
├── heic2jpeg.py          # メインスクリプト
├── requirements.txt      # 必要なPythonパッケージ
├── run_converter.bat     # バッチ実行用（ドラッグ＆ドロップ対応）
└── run_converter.ps1     # PowerShell実行用（ダブルクリックまたは引数実行）
```

## 依存ライブラリ
- Pillow
- pillow-heif
