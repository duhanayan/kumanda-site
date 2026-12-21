# Kebijakan Privasi

**League Remote**: remote ponsel untuk League of Legends (aplikasi desktop dan aplikasi iOS/Android)

Tanggal berlaku: **2026-12-19**

*Ini adalah terjemahan. Jika terdapat perbedaan dengan [versi bahasa Inggris](../privacy.html), versi bahasa Inggris yang berlaku.*

## Ringkasan

League Remote tidak menjual atau membagikan data pribadi. Tidak ada akun dan tidak ada iklan. Data game Anda
tetap berada di antara ponsel Anda dan komputer Anda sendiri di jaringan lokal Anda. Notifikasi iPhone opsional
melewati relay kecil yang tidak menyimpan apa pun (lihat "Notifikasi push" di bawah), aplikasi mengirim laporan
diagnostik, dan aplikasi ponsel mengirim statistik penggunaan anonim melalui Google Analytics for Firebase.
Keduanya tidak berisi Riot ID, obrolan, teman, atau detail pribadi lainnya, dan keduanya dapat dimatikan kapan
saja (lihat "Laporan diagnostik" dan "Statistik penggunaan" di bawah).

## Cara kerja League Remote

- **Aplikasi desktop** berjalan di komputer Anda sendiri. Aplikasi ini berkomunikasi dengan klien League of Legends yang
  berjalan di komputer yang sama (melalui API lokal klien di `127.0.0.1`) dan menyediakan antarmuka League Remote
  di jaringan lokal Anda.
- **Aplikasi ponsel** terhubung langsung ke aplikasi desktop tersebut melalui jaringan lokal
  Anda (Wi-Fi). Tidak ada yang dialirkan melalui server yang dioperasikan oleh pengembang, kecuali
  notifikasi iPhone opsional (lihat "Notifikasi push" di bawah).

## Data yang kami kumpulkan

**Hanya laporan diagnostik dan statistik penggunaan anonim.** Pengembang tidak mengumpulkan nama, Riot ID,
riwayat pertandingan, teman, atau obrolan. Keduanya dijelaskan di bagian "Laporan diagnostik" dan "Statistik
penggunaan" di bawah. Relay notifikasi yang dijelaskan di bawah hanya meneruskan pesan ke Apple dan tidak
menyimpan apa pun.

## Data yang diproses di perangkat Anda sendiri

Agar dapat berfungsi, League Remote menangani sebagian data secara lokal. Data ini tidak pernah meninggalkan perangkat atau jaringan Anda,
kecuali sebagaimana dijelaskan di bagian "Notifikasi push" di bawah:

- **Data klien League** (lobi, pemilihan champion, teman, obrolan, informasi pertandingan) dibaca dari
  klien League di komputer Anda dan ditampilkan di ponsel Anda. Data ini tidak disimpan oleh aplikasi ponsel melebihi
  apa yang diperlukan untuk menampilkannya.
- **Kunci akses:** proses pemasangan membuat kunci akses acak yang disimpan di komputer Anda (`.kumanda_key`)
  dan di ponsel Anda, sehingga hanya perangkat yang telah dipasangkan yang dapat mengendalikan aplikasi desktop.
- **Pengaturan** seperti bahasa, alamat komputer, dan preset autopilot disimpan secara lokal
  di ponsel atau komputer Anda.
- **Log debug opsional** (jika ada) hanya ditulis ke folder data League Remote di komputer Anda dan
  tidak pernah diunggah.

## Koneksi internet yang dibuat oleh aplikasi desktop

Aplikasi desktop membuat beberapa permintaan ke server publik. Tidak satu pun berisi Riot ID, data game,
kunci akses, atau data pribadi Anda lainnya; seperti permintaan web lainnya, permintaan ini memperlihatkan alamat IP Anda kepada
server yang Anda hubungi:

- **Pembaruan:** aplikasi paket memeriksa GitHub (`api.github.com`) untuk rilis League Remote yang lebih baru saat dimulai
  dan setiap 2 jam, lalu mengunduhnya dari GitHub. Menjalankan dari kode sumber atau mengatur
  `KUMANDA_NO_UPDATE=1` akan menonaktifkan fitur ini.
- **Nama mode game:** terjemahan resmi nama mode game diunduh dari CommunityDragon
  (`raw.communitydragon.org`), cermin publik data game League of Legends, sesuai bahasa
  ponsel Anda.

Aplikasi ponsel hanya terhubung ke komputer Anda sendiri; font sudah disertakan dan gambar game
berasal dari komputer Anda. Satu-satunya pengecualian adalah mode demo aplikasi ponsel, yang memuat
gambar champion dan ikon dari CommunityDragon.

## Laporan diagnostik

Untuk menemukan dan memperbaiki kesalahan serta bagian yang lambat, aplikasi ponsel dan aplikasi desktop
mengirim laporan diagnostik ke server laporan milik pengembang (`reports.leagueremote.com`). Cloudflare
meng-hosting server ini sebagai penyedia layanan dan dapat memproses data tersebut di luar negara Anda.

- **Yang dikirim:** laporan kesalahan (jenis kesalahan, di bagian mana dalam kode aplikasi kesalahan itu
  terjadi, layar yang sedang Anda buka, dan baris log terbaru aplikasi) serta ringkasan performa (seberapa
  lancar layar berjalan, baterai dan panas, kecepatan, penggunaan memori), beserta versi aplikasi, sistem
  operasi, model perangkat, dan ID instalasi acak yang tidak terhubung dengan Anda atau akun Riot Anda.
- **Yang tidak pernah dikirim:** Riot ID, nama pemain, teman, obrolan, detail pertandingan, kunci akses Anda,
  kata sandi, atau alamat email. Alamat IP Anda tidak disimpan.
- **Tujuan dan dasar hukum:** menjaga aplikasi tetap berfungsi dan cepat, yang merupakan kepentingan sah
  pengembang (GDPR Uni Eropa, KVKK Turki). Laporan tidak digunakan untuk iklan atau pembuatan profil dan tidak
  dijual atau dibagikan.
- **Berapa lama:** laporan dihapus secara otomatis paling lambat setelah 180 hari.
- **Cara mematikannya:** ada satu tombol untuk laporan kesalahan dan satu untuk statistik performa, di aplikasi
  ponsel pada **Profil → Diagnostik** dan di jendela aplikasi desktop pada **Diagnostik**. Mematikan tombol
  langsung menghentikan pengiriman.

## Statistik penggunaan (aplikasi ponsel)

Untuk melihat fitur mana yang digunakan dan bagian mana dari aplikasi yang sulit digunakan, aplikasi ponsel
mengirim statistik penggunaan anonim ke Google Analytics for Firebase (Google bertindak sebagai penyedia layanan
dan dapat memproses data tersebut di luar negara Anda).

- **Yang dikirim:** layar dan tab mana yang Anda buka dan berapa lama, tombol dan perintah mana yang Anda
  gunakan (misalnya "Cari match", "Lock In", "Pasangkan"), mode game dan ID champion yang terkait, kode
  kesalahan, jumlah dan durasi, beserta versi aplikasi, sistem operasi, model perangkat, bahasa, perkiraan
  negara (diturunkan oleh Google dari alamat IP, yang tidak disimpan oleh Google), dan ID instans aplikasi acak
  yang tidak terhubung dengan Anda atau akun Riot Anda.
- **Yang tidak pernah dikirim:** Riot ID, nama pemain atau teman, teks obrolan, ID akun, nama atau alamat
  komputer, kunci akses Anda, kata sandi, atau alamat email. ID iklan tidak dikumpulkan, dan data tidak
  digunakan untuk iklan, pelacakan lintas aplikasi, atau pembuatan profil.
- **Tujuan dan dasar hukum:** meningkatkan aplikasi, yang merupakan kepentingan sah pengembang (GDPR Uni Eropa,
  KVKK Turki).
- **Berapa lama:** Google menyimpan data peristiwa selama 2 bulan.
- **Cara mematikannya:** di aplikasi ponsel pada **Profil → Diagnostik → Bagikan statistik penggunaan**.
  Mematikannya langsung menghentikan pengiriman. Mode demo hanya mencatat bahwa mode itu dimulai dan diakhiri.

## Izin

- **Kamera:** hanya digunakan untuk memindai kode QR pemasangan yang ditampilkan oleh aplikasi desktop. Tidak ada foto atau video yang
  diambil, disimpan, atau dikirim.
- **Jaringan lokal:** digunakan untuk menemukan dan terhubung ke aplikasi desktop League Remote di jaringan Anda sendiri.
- **Notifikasi (opsional):** digunakan untuk memberi tahu Anda saat pertandingan ditemukan atau saat giliran Anda
  memilih atau melarang (ban). Anda dapat menolak atau mencabut izin ini kapan saja.

## Notifikasi push (opsional, iPhone)

Jika Anda mengaktifkan notifikasi di iPhone, aplikasi mendaftarkan token push Apple ke aplikasi desktop **milik Anda sendiri**.
Token tersebut hanya disimpan di komputer Anda (di folder data League Remote). Saat pertandingan ditemukan, saat tiba giliran Anda, atau
saat Live Activity di layar kunci berubah, komputer Anda mengirim permintaan singkat ke relay push League Remote (`push.leagueremote.com`),
yang meneruskannya ke Apple Push Notification service (APNs). Apple mewajibkan kunci pengiriman tetap berada di tangan pengembang,
itulah sebabnya relay ini ada.

Setiap permintaan ke relay hanya berisi: token push, peristiwa (misalnya "pertandingan ditemukan" atau "giliran Anda"), nama antrean,
nama champion yang Anda pilih, fase beserta timernya, dan alamat jaringan lokal komputer Anda (agar mengetuk notifikasi membuka
komputer yang tepat). Permintaan ini tidak berisi Riot ID, nama Summoner, chat, teman, atau riwayat pertandingan Anda. Teks
notifikasi adalah frasa tetap yang sudah tertanam di aplikasi.

Relay ini bersifat stateless: relay tidak menyimpan atau mencatat permintaan dan tidak menyimpan apa pun setelah meneruskan
notifikasi ke Apple. Relay berjalan di Cloudflare Workers, yang platformnya dapat menyimpan log teknis standar (seperti alamat IP)
sesuai kebijakan privasinya sendiri. Jika Anda memasang kunci APNs Anda sendiri di komputer, notifikasi dikirim langsung dari
komputer Anda ke Apple dan relay tidak digunakan. Mematikan notifikasi di aplikasi atau mengatur `KUMANDA_PUSH_RELAY=off`
menghentikan semua permintaan ke relay. Di Android,
notifikasi dibuat oleh aplikasi itu sendiri; tidak ada layanan push yang digunakan. Selama notifikasi
aktif, sebuah layanan latar belakang menjaga koneksi ke komputer Anda sendiri tetap terbuka agar aplikasi dapat mengetahui
pertandingan atau giliran Anda; layanan ini hanya terhubung ke komputer Anda.

## Pihak ketiga

League Remote tidak menyertakan SDK iklan atau pelacakan lintas aplikasi. Aplikasi ponsel menyertakan Google
Analytics for Firebase untuk statistik penggunaan anonim (lihat "Statistik penggunaan" di atas). Selain dengan
klien League di komputer Anda dan Live Client Data API lokal milik game, League Remote berkomunikasi dengan
GitHub dan CommunityDragon (lihat "Koneksi internet" di atas), server laporan milik pengembang (di-hosting di
Cloudflare), Google Analytics for Firebase, serta, jika Anda mengaktifkan notifikasi iPhone, relay push League
Remote (di-hosting di Cloudflare Workers) dan Apple APNs. Penggunaan League of Legends oleh Anda diatur oleh
ketentuan dan kebijakan privasi Riot Games sendiri.

## Anak-anak

League Remote tidak ditujukan untuk anak-anak dan tidak dengan sengaja mengumpulkan data pribadi dari mereka.

## Perubahan

Jika kebijakan ini berubah, versi terbaru akan dipublikasikan di alamat ini dengan tanggal berlaku
yang baru.

## Kontak

Pertanyaan atau permintaan: buka issue di
<https://github.com/duhanayan/league-remote-desktop/issues>. Versi terkini kebijakan ini tersedia di
<https://leagueremote.com/privacy.html>.

*League Remote tidak didukung oleh Riot Games dan tidak mencerminkan pandangan atau pendapat Riot Games atau
siapa pun yang secara resmi terlibat dalam memproduksi atau mengelola properti Riot Games. Riot Games, dan semua
properti terkait adalah merek dagang atau merek dagang terdaftar milik Riot Games, Inc.*
