# HEIC to JPEG Converter - PowerShell

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host "HEIC to JPEG Converter セットアップ" -ForegroundColor Green
Write-Host "==============================" -ForegroundColor Green

# スクリプトのディレクトリに移動
Set-Location -Path $PSScriptRoot

# 仮想環境を用意
if (Test-Path ".venv\Scripts\Activate.ps1") {
    Write-Host "仮想環境をアクティベートしています..." -ForegroundColor Yellow
    & .\.venv\Scripts\Activate.ps1
} else {
    Write-Host "仮想環境が見つかりません。作成します..." -ForegroundColor Yellow
    python -m venv .venv
    & .\.venv\Scripts\Activate.ps1
}

# 必要なパッケージをインストール
Write-Host ""
Write-Host "必要なパッケージをインストールしています..." -ForegroundColor Yellow
& .\.venv\Scripts\pip.exe install -r requirements.txt

# スクリプトを実行（ドラッグ＆ドロップ対応）
Write-Host ""
Write-Host "HEIC to JPEG Converter を起動しています..." -ForegroundColor Green
& .\.venv\Scripts\python.exe heic2jpeg.py @args

Write-Host ""
Write-Host "変換が完了しました。Enterキーを押して終了してください..." -ForegroundColor Green
Read-Host