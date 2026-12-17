"""Tkinter user interface for creating and saving receipts."""

import tkinter as tk
from pathlib import Path
from tkinter import messagebox

from store_receipt_management_software.models import Item, Receipt


class ReceiptApp:
    """Window and event handlers for the receipt application."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Store Receipt Management")
        self.items: list[Item] = []
        self.create_interface()

    def create_interface(self) -> None:
        tk.Label(self.root, text="Cashier Name:").grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        self.cashier_name_var = tk.StringVar()
        tk.Entry(self.root, textvariable=self.cashier_name_var).grid(row=0, column=1, padx=10, pady=10)

        fields = (("Item No:", 1), ("Item Name:", 2), ("Unit Price:", 3), ("Quantity:", 4))
        self.item_no_var = tk.StringVar()
        self.item_name_var = tk.StringVar()
        self.unit_price_var = tk.StringVar()
        self.quantity_var = tk.StringVar()
        variables = (self.item_no_var, self.item_name_var, self.unit_price_var, self.quantity_var)
        self.item_entries: list[tk.Entry] = []
        for (label, row), variable in zip(fields, variables):
            tk.Label(self.root, text=label).grid(row=row, column=0, padx=10, pady=10, sticky=tk.W)
            entry = tk.Entry(self.root, textvariable=variable)
            entry.grid(row=row, column=1, padx=10, pady=10)
            self.item_entries.append(entry)
        self.item_no_entry, self.item_name_entry, self.unit_price_entry, self.quantity_entry = self.item_entries

        tk.Button(self.root, text="Add Item", command=self.add_item).grid(row=5, column=0, columnspan=2, pady=10)
        self.receipt_text = tk.Text(self.root, state="disabled", width=60, height=15)
        self.receipt_text.grid(row=6, column=0, columnspan=2, padx=10, pady=10)
        tk.Button(self.root, text="Print Receipt", command=self.print_receipt).grid(row=7, column=0, columnspan=2, pady=10)

    def add_item(self) -> None:
        item_no = self.item_no_var.get().strip()
        item_name = self.item_name_var.get().strip()
        try:
            unit_price = float(self.unit_price_var.get())
            quantity = int(self.quantity_var.get())
            if not item_no or not item_name or unit_price < 0 or quantity <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter an item number, name, non-negative price, and positive quantity.")
            return

        self.items.append(Item(item_no, item_name, unit_price, quantity))
        messagebox.showinfo("Success", "Item added to receipt.")
        for entry in self.item_entries:
            entry.delete(0, tk.END)

    def print_receipt(self) -> None:
        receipt = Receipt.create(self.cashier_name_var.get().strip(), self.items.copy())
        rendered = self.format_receipt(receipt)
        self.receipt_text.config(state="normal")
        self.receipt_text.delete("1.0", tk.END)
        self.receipt_text.insert(tk.END, rendered)
        self.receipt_text.config(state="disabled")
        self.save_receipt_to_file(receipt, Path("receipt.txt"))
        messagebox.showinfo("Success", "Receipt printed and saved to 'receipt.txt'.")

    @staticmethod
    def format_receipt(receipt: Receipt) -> str:
        lines = [
            "===================================================",
            "            Store Receipt           ",
            "===================================================",
            f"Cashier: {receipt.cashier_name}",
            f"Date: {receipt.date}",
            "===================================================",
            "Item No | Name        | Unit Price | Qty | Total",
            "---------------------------------------------------",
        ]
        lines.extend(
            f"{item.item_no:<7} | {item.name:<10} | {item.unit_price:<9} FCFA | {item.quantity:<3} | {item.total_price:<5} FCFA"
            for item in receipt.items
        )
        lines.extend(("===================================================", f"Total: {receipt.calculate_total()} FCFA", "==================================================="))
        return "\n".join(lines) + "\n"

    @classmethod
    def save_receipt_to_file(cls, receipt: Receipt, filename: Path) -> None:
        filename.write_text(cls.format_receipt(receipt), encoding="utf-8")
