import time
from dogegen_driver import DogegenDriver
from gui_window import DogegenGui

class AppController:
    def __init__(self):
        self.initial_rgb = {"r": 128, "g": 128, "b": 128}
        self.initial_mode = "8"
        self.last_mode = self.initial_mode
        self.driver = DogegenDriver()
        self.gui = DogegenGui(self.initial_mode, self.initial_rgb)
        self.gui.on_color_commit_callback = self.handle_color_commit # type: ignore
        self.gui.on_close_callback = self.handle_close # type: ignore
        self.copy_format = "{r}\t{g}\t{b}" 
        self.gui.on_copy_callback = self.handle_copy_request # type: ignore

    def handle_color_commit(self, mode, r, g, b):
        is_10bit_new, is_10bit_old = "10" in mode, "10" in self.last_mode
        if is_10bit_new != is_10bit_old:
            r, g, b = (r*4, g*4, b*4) if is_10bit_new else (r//4, g//4, b//4)
            self.gui.set_values(mode, r, g, b)
        
        self.driver.send(f"mode {mode}")
        self.driver.send(f"window 100 {r} {g} {b}")
        self.last_mode = mode
        
    def handle_copy_request(self, r, g, b):
        """フォーマットに従って文字列を作成し、クリップボードに送る"""
        # formatメソッドで辞書を展開して置換
        text = self.copy_format.format(r=r, g=g, b=b)
        
        # クリップボードへコピー
        self.gui.clipboard_clear()
        self.gui.clipboard_append(text)
        print(f"クリップボードにコピーしました: {text}")

    def handle_close(self):
        self.driver.stop()
        self.gui.destroy()

    def check_driver_status(self):
        if self.driver.process and self.driver.process.poll() is not None: self.gui.destroy()
        else: self.gui.after(1000, self.check_driver_status)

    def run(self):
        self.driver.start()
        time.sleep(0.5)
        self.handle_color_commit(self.initial_mode, **self.initial_rgb)
        self.gui.after(1000, self.check_driver_status)
        self.gui.mainloop()

if __name__ == "__main__":
    AppController().run()