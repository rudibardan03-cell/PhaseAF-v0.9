# PhaseAF v0.9 — proyek APK Android

Aplikasi PhaseAF (Transfer Function, RTA, Delay/IR, Traces) dibungkus dengan Capacitor.
Aplikasi langsung terbuka ke PhaseAF tanpa halaman pembuka. Plugin native `AudioRecord`
meminta input USB dalam **2 kanal (L/R)** agar loopback sound card bisa dipakai.

## Build APK lewat GitHub Actions
1. Buat repositori baru di GitHub (Public atau Private).
2. Unggah **seluruh isi folder `PhaseAF-APK`** ke root repositori (folder `.github/workflows` harus ikut).
3. Tab **Actions** → **Build PhaseAF v0.9 APK** → **Run workflow**.
4. Setelah centang hijau, unduh artifact `PhaseAF-v0.9-debug-apk`, ekstrak, lalu pasang `app-debug.apk`.
   (Izinkan "pasang dari sumber tidak dikenal" bila diminta.)

## Pemakaian
- **Dengan sound card USB:** colok lewat OTG, buka aplikasi, izinkan mikrofon. Di **Setup → Perangkat input**
  pilih yang bertanda **(USB)**, lalu CONNECT. Status harus menampilkan "2 kanal · ref LOOPBACK".
  Sambungan: Output 2 (R) interface → Input 2, mikrofon ukur → Input 1.
- **Tanpa sound card:** pakai mic HP; aplikasi otomatis memakai referensi internal.
- File ekspor `.txt` tersimpan di folder **Download/PhaseAF**.

## Catatan
- Stereo tergantung dukungan USB Audio perangkat/Android/interface; plugin tidak bisa memaksa perangkat mono menjadi stereo.
- Build APK dan uji hardware belum dilakukan dari sini; hanya struktur proyek dan penyisipan shim yang diperiksa.
- Jika build gagal, kirim 30–50 baris log terakhir dari langkah yang merah.

## Struktur
- `www/index.html` — PhaseAF v0.9 (halaman utama aplikasi)
- `www/usb-stereo-shim.js` — jembatan audio native + penyimpanan file
- `ci/android/` — `MainActivity.java`, `UsbStereoPlugin.java`
- `ci/*.py` — penyisipan shim dan patch proyek Android
- `.github/workflows/build-apk.yml` — build otomatis
