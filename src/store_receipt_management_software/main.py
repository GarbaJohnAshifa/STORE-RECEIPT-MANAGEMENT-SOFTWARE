"""Application entry point."""

import tkinter as tk

from store_receipt_management_software.ui import ReceiptApp


def main() -> None:
    """Start the desktop application."""
    root = tk.Tk()
    ReceiptApp(root)
    root.mainloop()
