# dogegen GUI Controller

`dogegen.exe` を GUI から操作するための Windows 向け Python アプリです。  
RGB 値と出力モードを切り替えながら、外部プロセスにコマンドを送ります。

## 特徴

- 8bit / 10bit のモード切り替え
- RGB のスライダー操作
- 数値入力欄による直接入力
- `Ctrl+C` で現在値をコピー

## 必要なもの

- Windows
- Python
- `dogegen.exe`

## 設定

`dogegen.exe` の場所は `.env` の `DOGEGEN_PATH` で指定できます。  
指定がない場合は `dogegen.exe` をそのまま起動しようとします。

`.env.example` を参考にして、必要に応じて `.env` を作成してください。

```env
DOGEGEN_PATH=C:\path\to\dogegen.exe
```

## 起動方法

```powershell
python main.py
```

## 使い方

1. 画面上部で出力モードを選びます。
2. RGB スライダーまたは数値入力欄で値を調整します。
3. 必要に応じて `Ctrl+C` で現在の RGB 値をコピーします。

## ファイル構成

- `main.py`: アプリ全体の制御
- `gui_window.py`: Tkinter の画面
- `dogegen_driver.py`: `dogegen.exe` の起動とコマンド送信
- `CLAUDE.md`: このリポジトリ向けの作業メモ
- `.env.example`: 環境変数設定の例
