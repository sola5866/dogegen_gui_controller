import subprocess
import os
from dotenv import load_dotenv

class DogegenDriver:
    def __init__(self):
        load_dotenv()
        self.exe_path = os.getenv("DOGEGEN_PATH", "dogegen.exe")
        self.process = None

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
        if self.process and self.process.poll() is None:
            try:
                self.process.stdin.write(f"{command}\n") # type: ignore
                self.process.stdin.flush() # type: ignore
            except Exception as e:
                print(f"送信エラー: {e}")

    def stop(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()