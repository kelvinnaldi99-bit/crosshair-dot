# crosshair-dot
Just a fun side project — a lightweight, click-through center screen dot for Windows.
Proyek iseng (*fun side project*) — aplikasi titik tengah layar (*crosshair dot*) yang ringan, selalu di atas aplikasi lain (*always on top*), dan tembus klik (*click-through*) untuk Windows menggunakan Python dan `tkinter`.

## Fitur
- **Auto-Center:** Otomatis menyesuaikan posisi tepat di tengah layar mengikuti resolusi aktif.
- **Click-Through:** Tidak menghalangi klik mouse saat dipakai di game atau aplikasi lain.
- **Berjalan di Latar Belakang:** Menggunakan ekstensi `.pyw` sehingga tidak memunculkan jendela terminal hitam.
- **Mode Standby:** Saat pertama kali dijalankan, titik tersembunyi dulu dan baru muncul ketika hotkey ditekan.

## Kontrol Hotkey
- **`T`** : Tampilkan / sembunyikan titik.
- **`+`** : Ganti ke warna selanjutnya (Default: Hijau → Merah → Cyan → Kuning → Putih → Magenta).
- **`-`** : Ganti ke warna sebelumnya.

## Cara Menjalankan
1. Pastikan **Python** sudah terpasang di Windows.
2. Klik dua kali file `titik_tengah.pyw` untuk menjalankannya di latar belakang.
3. Tekan tombol **`T`** kapan saja untuk memunculkan atau menyembunyikan titik.

### Auto-Start Saat PC Menyala (Opsional)
1. Buat shortcut dari file `titik_tengah.pyw`.
2. Tekan **`Win + R`**, ketik `shell:startup`, lalu tekan **Enter**.
3. Pindahkan shortcut tersebut ke dalam folder **Startup** yang terbuka.

## Cara Mematikan Total
Buka **Task Manager** (`Ctrl + Shift + Esc`), cari proses **Python** (`pythonw.exe`), lalu klik **End task**.
