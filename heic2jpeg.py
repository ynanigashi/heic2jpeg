#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HEIC to JPEG Converter
HEICファイルをJPEGファイルに変換するスクリプト
"""

import sys
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

from PIL import Image
import pillow_heif


class HEICToJPEGConverter:
    def __init__(self):
        # HEIFサポートを有効化
        pillow_heif.register_heif_opener()

        # メインウィンドウを作成し非表示にする
        self.root = tk.Tk()
        self.root.withdraw()

    def select_heic_file(self):
        """HEICファイルを選択するダイアログを表示"""
        file_path = filedialog.askopenfilename(
            title="変換するHEICファイルを選択してください",
            filetypes=[
                ("HEIC files", "*.heic"),
                ("HEIF files", "*.heif"),
                ("All files", "*.*"),
            ],
        )
        return Path(file_path) if file_path else None

    def convert_heic_to_jpeg(
        self,
        heic_path: Path,
        quality: int = 95,
        overwrite: bool = False,
        show_dialogs: bool = True,
    ):
        """
        HEICファイルをJPEGに変換する

        Args:
            heic_path (Path): HEICファイルのパス
            quality (int): JPEG品質 (1-100)
            overwrite (bool): 既存JPEGを上書きするか
            show_dialogs (bool): ダイアログを表示するか

        Returns:
            Path | None: 変換されたJPEGファイルのパス、失敗時はNone
        """
        heic_path = Path(heic_path)

        if not heic_path.exists():
            msg = f"ファイルが見つかりません: {heic_path}"
            if show_dialogs:
                messagebox.showerror("エラー", msg)
            else:
                print(msg)
            return None

        if heic_path.suffix.lower() not in {".heic", ".heif"}:
            msg = "HEIC/HEIFファイルを指定してください。"
            if show_dialogs:
                messagebox.showerror("エラー", msg)
            else:
                print(f"{msg} -> {heic_path}")
            return None

        try:
            with Image.open(heic_path) as image:
                # RGBモードに変換（JPEGはRGBのみサポート）
                if image.mode != "RGB":
                    image = image.convert("RGB")

                jpeg_path = heic_path.with_suffix(".jpg")

                if jpeg_path.exists() and not overwrite:
                    response = True
                    if show_dialogs:
                        response = messagebox.askyesno(
                            "ファイルが存在します",
                            f"'{jpeg_path.name}' は既に存在します。上書きしますか？",
                        )
                    else:
                        print(f"スキップ: {jpeg_path}（既に存在）")
                        response = False

                    if not response:
                        return None

                image.save(jpeg_path, "JPEG", quality=quality, optimize=True)

                return jpeg_path

        except Exception as e:
            if show_dialogs:
                messagebox.showerror("エラー", f"変換に失敗しました:\n{str(e)}")
            else:
                print(f"変換に失敗しました: {heic_path} -> {e}")
            return None

    def convert_from_args(self, heic_files):
        """ドラッグ＆ドロップなど引数で渡されたファイルをまとめて変換"""
        had_error = False
        for file_path in heic_files:
            heic_path = Path(file_path)
            print(f"変換中: {heic_path}")
            jpeg_file = self.convert_heic_to_jpeg(
                heic_path,
                overwrite=True,
                show_dialogs=False,
            )
            if jpeg_file:
                print(f"完了: {jpeg_file}")
            else:
                had_error = True
        return 1 if had_error else 0

    def run(self):
        """GUI経由でのメイン処理"""
        try:
            heic_file = self.select_heic_file()

            if not heic_file:
                print("ファイルが選択されませんでした。")
                return

            if not heic_file.exists():
                messagebox.showerror("エラー", "選択されたファイルが見つかりません。")
                return

            if heic_file.suffix.lower() not in {".heic", ".heif"}:
                messagebox.showerror("エラー", "HEIC/HEIFファイルを選択してください。")
                return

            print(f"変換中: {heic_file}")
            jpeg_file = self.convert_heic_to_jpeg(heic_file)

            if jpeg_file:
                messagebox.showinfo(
                    "変換完了",
                    f"変換が完了しました。\n\n変換元: {heic_file.name}\n変換先: {jpeg_file.name}\n\n保存場所: {jpeg_file.parent}",
                )
                print(f"変換完了: {jpeg_file}")
            else:
                print("変換がキャンセルされました。")

        except Exception as e:
            error_msg = f"予期しないエラーが発生しました:\n{str(e)}"
            messagebox.showerror("エラー", error_msg)
            print(error_msg)

        finally:
            self.root.quit()


def main():
    """メイン関数"""
    print("HEIC to JPEG Converter")
    print("=" * 30)

    try:
        import pillow_heif  # noqa: F401
        from PIL import Image  # noqa: F401
    except ImportError as e:
        error_msg = (
            "必要なライブラリがインストールされていません:\n"
            f"{str(e)}\n\n以下のコマンドでインストールしてください:\n"
            "pip install pillow pillow-heif"
        )
        print(error_msg)
        try:
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("エラー", error_msg)
            root.quit()
        except Exception:
            pass
        sys.exit(1)

    converter = HEICToJPEGConverter()
    if len(sys.argv) > 1:
        sys.exit(converter.convert_from_args(sys.argv[1:]))
    converter.run()


if __name__ == "__main__":
    main()
