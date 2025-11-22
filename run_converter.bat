@echo off
setlocal
chcp 932 > nul

title HEIC to JPEG Converter
echo HEIC to JPEG Converter セットアップ
echo ==============================

rem スクリプトの場所に移動
cd /d "%~dp0"

rem 仮想環境を用意
if exist ".venv\Scripts\activate.bat" (
    echo 仮想環境をアクティベートしています...
    call ".venv\Scripts\activate.bat"
) else (
    echo 仮想環境が見つかりません。作成します...
    python -m venv .venv
    call ".venv\Scripts\activate.bat"
)

rem 必要なパッケージをインストール
echo.
echo 必要なパッケージをインストールしています...
pip install -r requirements.txt

rem スクリプトを実行（ドラッグ＆ドロップ対応）
echo.
echo HEIC to JPEG Converter を起動しています...
python heic2jpeg.py %*

echo.
echo 変換が完了しました。何かキーを押して終了してください...
pause > nul
endlocal
