import ctypes
import getpass
import platform
import shutil
import socket
import sys
import tkinter as tk


def get_info():
    ram_kb = ctypes.c_ulonglong()
    ctypes.windll.kernel32.GetPhysicallyInstalledSystemMemory(ctypes.byref(ram_kb))
    net = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    net.connect(("8.8.8.8", 80))
    ip = net.getsockname()[0]
    net.close()
    gb = 1024 ** 3
    free_gb = round(shutil.disk_usage("C:\\").free / gb, 1)
    info = (
        "User name:       " + getpass.getuser() + "\n"
        "Computer name:   " + socket.gethostname() + "\n"
        "Windows version: " + platform.win32_ver()[0] + "\n"
        "Windows edition: " + platform.win32_edition() + "\n"
        "Build number:    " + str(sys.getwindowsversion().build) + "\n"
        "RAM (GB):        " + str(round(ram_kb.value / 1024 ** 2, 1)) + "\n"
        "Free disk (GB):  " + str(free_gb) + "\n"
        "IP address:      " + ip
    )
    return info, free_gb


def refresh():
    global info
    info, free_gb = get_info()
    text.config(state="normal")
    text.delete("1.0", "end")
    text.insert("1.0", info)
    text.tag_remove("low", "1.0", "end")
    if free_gb < 10:
        start = "1.0 + %dc" % info.find("Free disk (GB):")
        text.tag_add("low", start, "%s lineend" % start)
    text.config(state="disabled")
    copy_btn.config(text="Copy")


def copy_text():
    root.clipboard_clear()
    root.clipboard_append(info)
    copy_btn.config(text="Copied!")


root = tk.Tk()
root.title("My Info")

text = tk.Text(root, height=8, width=40, font=("Consolas", 11), bd=0, relief="flat")
text.tag_config("low", foreground="red")
text.pack(padx=20, pady=20)

btns = tk.Frame(root)
btns.pack(pady=(0, 20))
copy_btn = tk.Button(btns, text="Copy", command=copy_text)
copy_btn.pack(side="left", padx=5)
tk.Button(btns, text="Refresh", command=refresh).pack(side="left", padx=5)

info = ""
refresh()
root.mainloop()
