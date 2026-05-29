from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from typing import Callable, Optional

ColorCommitCallback = Callable[[str, int, int, int], None]
CopyCallback = Callable[[int, int, int], None]


class DogegenGui(tk.Tk):
    def __init__(self, initial_mode: str, initial_rgb: dict[str, int]):
        super().__init__()
        self.title("dogegen コントローラー")
        self.geometry("450x350")
        self.on_color_commit_callback: Optional[ColorCommitCallback] = None
        self.on_close_callback: Optional[Callable[[], None]] = None
        self.on_copy_callback: Optional[CopyCallback] = None
        self._create_widgets()
        self.set_values(initial_mode, initial_rgb["r"], initial_rgb["g"], initial_rgb["b"])
        self.bind("<Control-c>", lambda e: self._on_copy())  # Ctrl+Cでコピー

    def _create_widgets(self):
        frame_mode = ttk.LabelFrame(self, text=" 出力モード選択 ")
        frame_mode.pack(fill="x", padx=15, pady=10)
        self.mode_var = tk.StringVar()
        for text, val in [("8bit SDR", "8"), ("10bit SDR", "10"), ("8bit HDR", "8_hdr"), ("10bit HDR", "10_hdr")]:
            ttk.Radiobutton(frame_mode, text=text, value=val, variable=self.mode_var,
                            command=self._on_commit).pack(side="left", padx=5, pady=5)

        frame_sliders = ttk.LabelFrame(self, text=" RGB カラー調整 ")
        frame_sliders.pack(fill="both", expand=True, padx=15, pady=10)
        self.r_entry, self.r_slider = self._create_row(
            frame_sliders, 0, "Red", "red")
        self.g_entry, self.g_slider = self._create_row(
            frame_sliders, 1, "Green", "green")
        self.b_entry, self.b_slider = self._create_row(
            frame_sliders, 2, "Blue", "blue")
        self.protocol("WM_DELETE_WINDOW",
                      lambda: self.on_close_callback and self.on_close_callback())
        btn_copy = ttk.Button(self, text="値をコピー (Ctrl+C)",
                              command=self._on_copy)
        btn_copy.pack(pady=10)

    def _create_row(self, parent, row_idx, label, color):
        ttk.Label(parent, text=label, foreground=color).grid(
            row=row_idx, column=0, padx=5, pady=5)
        entry = ttk.Entry(parent, width=6)
        entry.bind("<Return>", lambda e: self._on_commit())
        entry.bind("<MouseWheel>",
                   lambda e: self._on_mousewheel(e, entry, False))
        entry.grid(row=row_idx, column=1, padx=5, pady=5)
        slider = ttk.Scale(parent, from_=0, to=255, orient="horizontal",
                           command=lambda v: self._sync_entry(v, entry))
        slider.bind("<MouseWheel>",
                    lambda e: self._on_mousewheel(e, slider, True))
        slider.bind(
            "<Button-1>", lambda e: [slider.focus_set(), self._on_slider_click(e, entry)])
        slider.bind("<ButtonRelease-1>", self._on_commit)
        for k in ["<KeyPress-Up>", "<KeyPress-Down>", "<KeyPress-Right>", "<KeyPress-Left>"]:
            slider.bind(k, lambda e: self._on_key_adjust(e))
        slider.grid(row=row_idx, column=2, padx=5, pady=5, sticky="ew")
        parent.columnconfigure(2, weight=1)
        return entry, slider

    def set_values(self, mode, r, g, b):
        self.mode_var.set(mode)
        max_val = 1023 if "10" in mode else 255
        for s in [self.r_slider, self.g_slider, self.b_slider]:
            s.config(to=max_val, command="")
        for s, v in zip([self.r_slider, self.g_slider, self.b_slider], [r, g, b]):
            s.set(v)
        for e, v in zip([self.r_entry, self.g_entry, self.b_entry], [r, g, b]):
            e.delete(0, tk.END)
            e.insert(0, str(v))
        for s in [self.r_slider, self.g_slider, self.b_slider]:
            s.config(command=lambda v, s=s: self._sync_entry(
                v, self._get_entry(s)))

    def _get_entry(self, slider):
        return {self.r_slider: self.r_entry, self.g_slider: self.g_entry, self.b_slider: self.b_entry}[slider]

    def _sync_entry(self, val, entry):
        entry.delete(0, tk.END)
        entry.insert(0, str(int(float(val))))

    def _on_slider_click(self, e, entry):
        val = (e.x / e.widget.winfo_width()) * e.widget['to']
        e.widget.set(val)
        self._sync_entry(val, entry)

    def _on_key_adjust(self, e):
        self.after(10, self._on_commit)

    def _on_mousewheel(self, e, w, is_s):
        step = 1
        delta = (e.delta // 120) if e.delta != 0 else (1 if e.num == 4 else -1)

        target_slider = w if is_s else self._get_slider_by_entry(w)
        if target_slider is None:
            return "break"

        current_val = float(w.get())
        new_val = max(0, min(current_val + (delta * step), float(self.r_slider["to"])))

        target_slider.set(new_val)
        self._sync_entry(new_val, self._get_entry(target_slider))

        self._on_commit()
        return "break"

    def _on_copy(self):
        if self.on_copy_callback:
            try:
                r, g, b = int(self.r_entry.get()), int(self.g_entry.get()), int(self.b_entry.get())
                self.on_copy_callback(r, g, b)
            except ValueError:
                return

    def _get_slider_by_entry(self, entry):
        """エントリーに対応するスライダーを返す補助メソッド"""
        mapping = {self.r_entry: self.r_slider,
                   self.g_entry: self.g_slider, self.b_entry: self.b_slider}
        return mapping.get(entry)

    def _on_commit(self, e=None):
        if self.on_color_commit_callback:
            try:
                self.on_color_commit_callback(self.mode_var.get(), int(self.r_entry.get()), int(self.g_entry.get()), int(self.b_entry.get()))
            except ValueError:
                return
