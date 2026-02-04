import tkinter as tk
from ui.app import StegoApp

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

root = tk.Tk()
app = StegoApp(root)
root.mainloop()
