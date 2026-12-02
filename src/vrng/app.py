import tkinter as tk

from vrng.config import AppConfig
from vrng.logic import generate_number, is_success


class Application:
    def __init__(self, config: AppConfig) -> None:
        self.config = config

        self.window = tk.Tk()
        self.window.title("VRNG - 1.0")
        self.window.resizable(False, False)
        self.window.attributes("-topmost", True)

        self._create_widgets()
        self._set_window_position()

    def _create_widgets(self) -> None:
        self.frame = tk.Frame(self.window, padx=8, pady=8)
        self.frame.pack()

        self.result_label = tk.Label(
            self.frame,
            text="Select a probability",
            width=28,
            pady=8,
        )
        self.result_label.pack()

        self.buttons_frame = tk.Frame(self.frame)
        self.buttons_frame.pack()

        for value in self.config.buttons:
            button = tk.Button(
                self.buttons_frame,
                text=f"{value}%",
                command=lambda threshold=value: self._handle_click(
                    threshold
                ),
            )
            button.pack(side=tk.LEFT, padx=2, pady=4)

    def _set_window_position(self) -> None:
        self.window.update_idletasks()

        width = self.window.winfo_width()
        height = self.window.winfo_height()

        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()

        left = max(0, min(self.config.left, screen_width - width))
        top = max(0, min(self.config.top, screen_height - height))

        self.window.geometry(f"+{left}+{top}")

    def _handle_click(self, threshold: int) -> None:
        draw = generate_number()
        success = is_success(draw, threshold)

        self.result_label.configure(
            text=f"{'YES' if success else 'NO'} ({draw} / {threshold}%)",
            background=(
                self.config.color_yes
                if success
                else self.config.color_no
            ),
        )

    def run(self) -> None:
        self.window.mainloop()
