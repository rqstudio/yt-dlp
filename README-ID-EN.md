# yt-dlp — Easy-to-Understand Guide / Panduan yang Mudah Dipahami

## English

### What is yt-dlp?

yt-dlp is an open-source command-line tool for downloading audio and video from YouTube and many other sites. It lets you list the formats a page offers, pick the quality you want, save subtitles, and control the output file name.

Please use it only for media you have the right to save — for example your own uploads, media published under a licence that allows downloading, or content the rights holder has given you permission to keep. Respect each site's terms and the rights of creators.

### Install

Python 3.10 or newer is required.

```bash
pip install -U yt-dlp
```

For merging separate video and audio streams, or converting audio (for example to MP3), also install [FFmpeg](https://ffmpeg.org/) and make sure it is available on your `PATH`.

Check that the installation works:

```bash
yt-dlp --version
```

### Basic use

First, list the formats available for a page without downloading anything:

```bash
yt-dlp -F "https://example.com/your-own-video"
```

Download the best available quality:

```bash
yt-dlp "https://example.com/your-own-video"
```

Pick a specific format code from the `-F` list:

```bash
yt-dlp -f 18 "https://example.com/your-own-video"
```

Save audio only, converted to MP3 (requires FFmpeg):

```bash
yt-dlp --extract-audio --audio-format mp3 "https://example.com/your-own-video"
```

Control the output file name with a template:

```bash
yt-dlp -o "%(title)s.%(ext)s" "https://example.com/your-own-video"
```

### Good to know

- Run `yt-dlp --help` to see all options, including subtitle download (`--write-subs`), playlists, and format selection rules.
- Keep yt-dlp up to date with `pip install -U yt-dlp`; sites change often, and updates carry the fixes.
- Some sites require sign-in or restrict downloads. If a download is not permitted, do not work around the restriction — use the media only in the ways the rights holder allows.

---

## Bahasa Indonesia

### Apa itu yt-dlp?

yt-dlp adalah alat command line open source untuk mengunduh audio dan video dari YouTube dan banyak situs lain. Alat ini memungkinkanmu melihat daftar format yang tersedia di sebuah halaman, memilih kualitas yang diinginkan, menyimpan subtitle, dan mengatur nama file hasil unduhan.

Gunakan hanya untuk media yang memang berhak kamu simpan — misalnya unggahanmu sendiri, media yang diterbitkan dengan lisensi yang mengizinkan pengunduhan, atau konten yang pemilik haknya memberi izin untuk kamu simpan. Hormati ketentuan setiap situs dan hak para kreator.

### Instalasi

Dibutuhkan Python 3.10 atau yang lebih baru.

```bash
pip install -U yt-dlp
```

Untuk menggabungkan stream video dan audio yang terpisah, atau mengubah audio (misalnya menjadi MP3), pasang juga [FFmpeg](https://ffmpeg.org/) dan pastikan tersedia di `PATH`.

Periksa apakah instalasi berhasil:

```bash
yt-dlp --version
```

### Pemakaian dasar

Pertama, lihat daftar format yang tersedia pada sebuah halaman tanpa mengunduh apa pun:

```bash
yt-dlp -F "https://example.com/video-milikmu"
```

Unduh kualitas terbaik yang tersedia:

```bash
yt-dlp "https://example.com/video-milikmu"
```

Pilih kode format tertentu dari daftar `-F`:

```bash
yt-dlp -f 18 "https://example.com/video-milikmu"
```

Simpan audio saja, diubah menjadi MP3 (membutuhkan FFmpeg):

```bash
yt-dlp --extract-audio --audio-format mp3 "https://example.com/video-milikmu"
```

Atur nama file hasil unduhan dengan template:

```bash
yt-dlp -o "%(title)s.%(ext)s" "https://example.com/video-milikmu"
```

### Perlu diketahui

- Jalankan `yt-dlp --help` untuk melihat semua opsi, termasuk unduh subtitle (`--write-subs`), playlist, dan aturan pemilihan format.
- Perbarui yt-dlp secara berkala dengan `pip install -U yt-dlp`; situs sering berubah, dan pembaruan membawa perbaikannya.
- Sebagian situs mewajibkan masuk (sign-in) atau membatasi unduhan. Jika unduhan tidak diizinkan, jangan mengakali batasan tersebut — gunakan media hanya dengan cara yang diizinkan pemilik haknya.
