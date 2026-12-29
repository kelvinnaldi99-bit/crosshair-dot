# ==============================================================================
# Project     : crosshair-dot (Titik Tengah Layar)
# Author      : Projek X (https://github.com/kelvinnaldi99-bit)
# Copyright   : (c) 2026 Projek X. All Rights Reserved.
# License     : Proprietary — Dilarang menyalin, memodifikasi, atau
#               mendistribusikan ulang kode ini tanpa izin tertulis dari pemilik.
# ==============================================================================

import ctypes
import tkinter as tk

__author__ = "Projek X"
__copyright__ = "Copyright (c) 2026 Projek X. All Rights Reserved."
__license__ = "Proprietary - All Rights Reserved"
__version__ = "1.0.0"

# --- Pengaturan Awal ---
UKURAN_TITIK = 6  # Diameter titik (pixel)
DAFTAR_WARNA = [
    "#00FF00",  # Hijau terang (Default)
    "#FF0000",  # Merah
    "#00FFFF",  # Cyan
    "#FFFF00",  # Kuning
    "#FFFFFF",  # Putih
    "#FF00FF",  # Magenta
]
TRANSPARAN_BG = "#010101"

indeks_warna = 0
resolusi_terakhir = (0, 0)
titik_aktif = False  # Mulai dalam keadaan MATI / STANDBY

# --- Setup Window ---
root = tk.Tk()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.attributes("-transparentcolor", TRANSPARAN_BG)
root.config(bg=TRANSPARAN_BG)
root.withdraw()  # Sembunyikan titik saat pertama kali dijalankan

canvas = tk.Canvas(
    root,
    width=UKURAN_TITIK,
    height=UKURAN_TITIK,
    bg=TRANSPARAN_BG,
    highlightthickness=0,
)
canvas.pack()

titik_id = canvas.create_oval(
    0,
    0,
    UKURAN_TITIK,
    UKURAN_TITIK,
    fill=DAFTAR_WARNA[indeks_warna],
    outline="",
)

# Terapkan click-through (tembus klik) via Windows API
root.update_idletasks()
hwnd = ctypes.windll.user32.GetParent(root.winfo_id())
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x00080000
WS_EX_TRANSPARENT = 0x00000020
style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
ctypes.windll.user32.SetWindowLongW(
    hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED | WS_EX_TRANSPARENT
)


def sesuaikan_posisi_layar():
  """Otomatis memindahkan titik ke tengah jika resolusi layar berubah."""
  global resolusi_terakhir
  lebar = ctypes.windll.user32.GetSystemMetrics(0)
  tinggi = ctypes.windll.user32.GetSystemMetrics(1)

  if (lebar, tinggi) != resolusi_terakhir:
    resolusi_terakhir = (lebar, tinggi)
    x = (lebar // 2) - (UKURAN_TITIK // 2)
    y = (tinggi // 2) - (UKURAN_TITIK // 2)
    root.geometry(f"{UKURAN_TITIK}x{UKURAN_TITIK}+{x}+{y}")

  root.after(500, sesuaikan_posisi_layar)


# Status penekanan tombol agar tidak loncat berkali-kali saat ditahan
t_ditekan = False
plus_ditekan = False
minus_ditekan = False


def cek_hotkey():
  """Cek tombol T (toggle on/off), + (warna berikutnya), dan - (warna sebelumnya)."""
  global indeks_warna, t_ditekan, plus_ditekan, minus_ditekan, titik_aktif

  VK_T = 0x54
  VK_OEM_PLUS = 0xBB  # Tombol = / + di keyboard utama
  VK_ADD = 0x6B  # Tombol + di Numpad
  VK_OEM_MINUS = 0xBD  # Tombol - di keyboard utama
  VK_SUBTRACT = 0x6D  # Tombol - di Numpad

  # 1. Cek tombol T (Munculkan / Sembunyikan)
  t_sekarang = bool(ctypes.windll.user32.GetAsyncKeyState(VK_T) & 0x8000)
  if t_sekarang and not t_ditekan:
    titik_aktif = not titik_aktif
    if titik_aktif:
      root.deiconify()
    else:
      root.withdraw()
    t_ditekan = True
  elif not t_sekarang:
    t_ditekan = False

  # 2. Cek tombol + (Warna Selanjutnya)
  plus_sekarang = bool(
      (ctypes.windll.user32.GetAsyncKeyState(VK_OEM_PLUS) & 0x8000)
      or (ctypes.windll.user32.GetAsyncKeyState(VK_ADD) & 0x8000)
  )
  if plus_sekarang and not plus_ditekan:
    indeks_warna = (indeks_warna + 1) % len(DAFTAR_WARNA)
    canvas.itemconfig(titik_id, fill=DAFTAR_WARNA[indeks_warna])
    plus_ditekan = True
  elif not plus_sekarang:
    plus_ditekan = False

  # 3. Cek tombol - (Warna Sebelumnya)
  minus_sekarang = bool(
      (ctypes.windll.user32.GetAsyncKeyState(VK_OEM_MINUS) & 0x8000)
      or (ctypes.windll.user32.GetAsyncKeyState(VK_SUBTRACT) & 0x8000)
  )
  if minus_sekarang and not minus_ditekan:
    indeks_warna = (indeks_warna - 1) % len(DAFTAR_WARNA)
    canvas.itemconfig(titik_id, fill=DAFTAR_WARNA[indeks_warna])
    minus_ditekan = True
  elif not minus_sekarang:
    minus_ditekan = False

  root.after(50, cek_hotkey)


sesuaikan_posisi_layar()
cek_hotkey()

root.mainloop()
