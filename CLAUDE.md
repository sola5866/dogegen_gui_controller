# プロジェクトメモ

このリポジトリは、`dogegen.exe` を標準入力経由で操作する Windows 向けの小さな Python GUI です。

## 構成

- `main.py`: アプリ全体の制御と起動・終了処理
- `gui_window.py`: モード選択、RGB スライダー、コピー操作の Tkinter 画面
- `dogegen_driver.py`: `dogegen.exe` の起動とコマンド送信
- `.env`: `DOGEGEN_PATH` を上書きするための任意のローカル設定
- `check_syntax.ps1`: このワークスペース内の Python 実行環境で構文チェックを行うスクリプト

## 現在の動作

- 起動時に `dogegen.exe` を立ち上げます。
- GUI の変更に応じて `mode ...` と `window ...` のコマンドを送ります。
- RGB 値は 8bit と 10bit の切り替え時に 4 倍または 1/4 に変換します。
- `Ctrl+C` で現在の RGB 値をタブ区切りでコピーします。

## 作業ルール

- 変更は小さく、対象を絞って行うこと。
- Windows で動く前提を壊さないこと。
- `# type: ignore` は、明確な理由がある場合だけ使うこと。
- できるだけ型を明示し、広すぎる `except:` は避けること。
- ユーザーが触った変更を、依頼範囲外で上書きしないこと。

## 確認方法

構文チェックは次のコマンドで実行します。

```powershell
.\check_syntax.ps1
```

PowerShell の実行ポリシーが厳しい環境では、次のラッパーでも実行できます。

```cmd
check_syntax.cmd
```

`check_syntax.ps1` は、このリポジトリ内の `.py` ファイルを自動で見つけて順番に構文チェックします。  
Python は `python`、`py`、`python3` の順で PATH から探します。
