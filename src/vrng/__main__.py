import tkinter as tk
from tkinter import messagebox

from vrng.app import Application
from vrng.config import load_config


def main() -> None:
    try:
        config = load_config()
        app = Application(config)
        app.run()

    except (RuntimeError, tk.TclError) as error:
        messagebox.showerror("VRNG - Error", str(error))


if __name__ == "__main__":
    main()
