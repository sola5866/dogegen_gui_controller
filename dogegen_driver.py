from __future__ import annotations

import subprocess
import os
from typing import Optional

from dotenv import load_dotenv

class DogegenDriver:
    def __init__(self):
        load_dotenv()
        self.exe_path = os.getenv("DOGEGEN_PATH", "dogegen.exe")
        self.process: Optional[subprocess.Popen[str]] = None

    def start(self):
        if self.process and self.process.poll() is None:
            return
        try:
            self.process = subprocess.Popen(
                [self.exe_path],
                stdin=subprocess.PIPE,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                text=True,
                bufsize=1,
                creationflags=subprocess.CREATE_NO_WINDOW
            )
        except FileNotFoundError:
            print(f"エラー: {self.exe_path} が見つかりません。")

    def send(self, command):
        if not self.process or self.process.poll() is not None:
            return

        if self.process.stdin is None:
            print("送信エラー: 標準入力が利用できません。")
            return

        try:
            self.process.stdin.write(f"{command}\n")
            self.process.stdin.flush()
        except Exception as e:
            print(f"送信エラー: {e}")

    def stop(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()
