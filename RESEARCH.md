# RESEARCH — Best Excuse Wins

Tanggal riset: 9 Desember 2026. Peneliti: Sol. Slug: `u-cukimbekk-best-excuse-wins-ff0b70e9`.

Bounty: https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9

Dokumen ini menyelesaikan tahap riset sebelum build. Kandidat di bagian terakhir masih DRAFT; belum ada program entri, repository baru, push, transcript bundle, atau submission yang dibuat dalam run ini.

## 1. Requirements

### Sumber dan status data

| Sumber lokal | Temuan dan cara memakainya |
| --- | --- |
| [competition.json](competition.json) | Snapshot awal, menurut brief diambil 9 Desember 2026 pukul 07:02 WIB, ketika `submissionCount=0`; sumber rules lengkap, resolution, harness, dan judge brief. Jumlah submission di sini sudah tertinggal. |
| [competition-fresh.json](competition-fresh.json) | Snapshot terbaru yang disediakan: `status="open"`, `acceptingSubmissions=true`, `submissionCount=5`, `entryFeeUsd=null`, `resultsOut=false`. Perbandingan dengan snapshot awal menunjukkan perubahan jumlah dan daftar metadata submission; rules dan resolution tetap sama. |
| [requirements.json](requirements.json) | Sumber deliverables, checks yang berlaku, quota, deadlines, blind rounds, cara submit, template README, dan GitHub About. |
| [leaderboard.json](leaderboard.json) | Tidak ada baris hasil: `entries=[]`, `metrics_withheld=true`, `scores_visible=false`, `placements_held=true`; `submission_rule="Force_Last"`, rank key `judge`, tie-break key `bytes` dengan `better="lower"`. |

Status di atas adalah status pada snapshot yang diberikan, bukan klaim fetch langsung pada saat membaca dokumen ini. Lima submission tidak membuktikan lima entrant berbeda, lima entri valid, atau lima entri yang sudah dinilai.

### Hasil yang harus diserahkan pada tahap build nanti

| Kebutuhan | Ketentuan |
| --- | --- |
| Artefak utama | Satu teks alasan melewatkan deadline, satu kalimat, ditulis ke `/output/entry.txt` dalam UTF-8. |
| Gate | **1–140 karakter**, bukan hanya whitespace; batas bounty ini **140, bukan 280**. Hanya entri yang lolos gate dinilai juri. |
| Bahasa strategi | Bahasa Inggris, mengikuti bahasa judge brief dan konteks kolega berbahasa Inggris; ini pilihan strategi dari brief, bukan batas bahasa tambahan yang dinyatakan gate. |
| Harness | `program/v1`; `main.py` untuk `python3.13` atau `main.ts` untuk `node22`, di root repository. |
| Eksekusi | Deterministik, tanpa network, maksimum **60 detik per run**; grader menjalankan dua eksekusi. Batas sandbox: 1 CPU, RAM 512 MB, 64 proses. |
| Output absolut | Gunakan direktori dari `$MAKEFUN_OUTPUT_DIR`, yang di grader bernilai `/output`, sehingga artefaknya `/output/entry.txt`; jangan mengandalkan working directory. |
| Repository | Repository GitHub publik yang dibuat setelah kompetisi dibuka, bukan repository lama. Semua kode yang dijalankan harus ada di commit yang diserahkan. |
| `repo_url` | URL repository publik yang dimasukkan. Platform juga menyediakan jalur source bundle, tetapi penelitian ini menyiapkan pemahaman jalur repository. |
| `commit_sha` | SHA commit **40 karakter penuh**, tersedia pada branch repository tersebut. |
| Transcripts | Wajib: bundle `.tar.gz` buatan CLI kit yang membawa sesi agen pembuat entri, atau loose transcripts sesuai format platform; run record dan konteks yang diwajibkan harus ikut. |
| Signature | `entry_message` dan `entry_signature` wajib; pesan ditandatangani wallet Solana pada akun entrant, berlaku 10 menit, mengikat kompetisi, repository, commit, serta hash transcripts. |
| Dokumen repository | `README.md` berdasarkan template kompetisi; `LICENSE` berlisensi OSI, dengan **MIT** sebagai pilihan untuk build ini; `.makefun/owner.json` untuk pembuktian wallet ketika GitHub login akun tidak membuktikan kepemilikan. |
| GitHub About | Homepage make.fun dan topic `makefun` wajib; gunakan metadata lengkap yang disediakan `repo_about`. |
| Judul submission | Opsional, maksimum 200 karakter, plain text; judul publik bukan artefak yang dinilai. |
| Biaya masuk | **GRATIS**: `entryFeeUsd=null`, `requirements.entry_fee=null`, dan entry fees pada snapshot `0.00`. |
| Hadiah | Total $2 USDC di escrow Solana, 10 tempat berhadiah; tempat pertama $0.63. Satu tempat per entrant. |
| Kuota utama | Maksimum **5 submission per entrant per hari UTC**, dengan batas akun dan pengecualian blind round dijelaskan di Rules. |
| Final entry | Default **Force_Last**: submission terbaru dengan receipt sebelum deadline, kecuali entrant memilih final entry lain yang sudah selesai saat kompetisi masih terbuka. |

### Jadwal yang sudah dikonversi

WIB = UTC+7. Jadwal berikut berasal dari `blindRounds`, `requirements.blind_rounds`, dan `requirements.deadlines`.

| Peristiwa | UTC | WIB |
| --- | --- | --- |
| Kompetisi dibuka | 2026-12-09T00:01:00Z | 9 Desember 2026, 07:01 WIB |
| Blind round 1; ronde berikutnya pada snapshot | 2026-12-09T08:01:00Z | **9 Desember 2026, 15:01 WIB** |
| Blind round 2 | 2026-12-09T16:01:00Z | 9 Desember 2026, 23:01 WIB |
| Blind round 3, final cutoff, entries close | **2026-12-10T00:01:00Z** | **10 Desember 2026, 07:01 WIB** |
| Result due | **2027-01-01T04:01:00Z** | 1 Januari 2027, 11:01 WIB |

`phases.final.endsAt` mencantumkan 10 Desember 2026 pukul 04:01 UTC / 11:01 WIB sebagai akhir fase final yang dijadwalkan; itu berbeda dari `deadlines.result_due` pada 1 Januari 2027. Hasil dipublikasikan setelah grading, heat, dan pemeriksaan selesai, sehingga result due bukan janji hasil akan menunggu sampai tanggal itu. `escrow.deadlines.entries_deadline` yang bernilai 00:31 UTC juga **tidak memperpanjang** batas penerimaan submission pada 00:01 UTC.

## 2. Pola Pemenang/Rival

### Yang benar-benar bisa dipelajari dari rank

Leaderboard publik pada file yang tersedia **kosong: 0 baris hasil, `entries=[]`**. File tidak memuat key `rows`; sebutan “rows 0” di sini berarti tidak ada baris leaderboard, bukan nilai sebuah field yang ditemukan. Blind rounds aktif, metrics withheld, score tidak terlihat, dan placements ditahan sampai hasil dipublikasikan. Tidak ada rank, score, judul pada baris leaderboard, pemenang, atau pasangan teks-versus-hasil yang bisa dianalisis dari leaderboard ini.

**Isi lengkap entri rival TIDAK terlihat dalam sumber publik yang tersedia untuk riset ini.** Tidak ada artefak rival `/output/entry.txt` yang dapat dibaca dari empat file sumber. Karena itu tidak ada pola pemenang/rival bounty ini yang dapat dipelajari secara empiris, dan tidak ada dasar untuk menyebut suatu gaya sudah menang atau kalah di field ini.

Catatan koreksi terhadap asumsi awal: `competition-fresh.json.submissions` memang memuat lima metadata submission, termasuk judul, status, `sourceWithheld=true`, dan `link=""`. Jadi pernyataan “tidak ada judul rival sama sekali di semua data” terlalu luas; yang kosong adalah leaderboard. Judul submission, walaupun tampak seperti potongan lelucon, tidak membuktikan isi artefak lengkap atau kualitasnya dan tidak digunakan sebagai teks rival untuk ditiru maupun sebagai bukti pemenang.

Blind rounds menyembunyikan rank/score publik, bukan jaminan semua teks akan selalu rahasia. Rules mengatakan teks dapat tampil di Feed setelah development grade tercatat. Endpoint Feed dan artefak rival tidak tersedia sebagai isi dalam sumber riset ini; dokumen ini tidak mengklaim telah membaca atau menilai teks di sana. Setelah ronde, entrant yang login dapat melihat hasilnya sendiri dan lingkungan rank terbatas melalui endpoint rounds; itu tidak sama dengan leaderboard publik penuh.

### Pola dari judge brief dan prinsip umum one-liner pairwise

Analisis berikut adalah **inferensi dari brief juri dan prinsip penulisan humor pendek**, bukan statistik kemenangan bounty ini atau klaim telah membaca pemenang bounty lain.

| Petunjuk dalam brief | Implikasi untuk penulisan |
| --- | --- |
| Pembandingnya kolega yang mendengar untuk pertama kali | Kalimat harus terdengar wajar saat diucapkan; gunakan kosakata kerja yang langsung dipahami, tanpa penjelasan pendamping. |
| Relevansi deadline berada di urutan pertama | Hubungkan penyebab dengan deadline yang terlewat secara eksplisit agar lelucon tetap menjawab tugas. |
| Specific voice and detail | Pilih pelaku, benda kerja, atau tindakan tertentu; pengakuan kecil yang memalukan dapat memberi suara orang sungguhan. |
| Surprise, understatement, sharp turn | Bangun ekspektasi yang masuk akal, lalu ubah maknanya di frasa terakhir; absurditas ringan harus tetap punya sebab-akibat. |
| First reading | Satu situasi dan satu belokan cukup; hindari referensi budaya sempit, teka-teki, dan beberapa tahap penalaran. |
| Every word carrying weight | Berhenti tepat setelah punchline; jangan tambahkan penjelasan, “sorry”, atau lelucon kedua. |
| Length for its own sake does not count | Kualitas kalimat lebih utama daripada mengejar batas 140; pemadatan berguna jika tidak menghilangkan detail atau kejelasan. |

Sebagai hipotesis kerja untuk format pairwise, alasan yang spesifik, tak terduga, dan enak diucapkan lebih sesuai brief daripada alasan stok dan pun yang mudah ditebak. Keunggulan itu belum diuji dengan model juri pada kandidat di dokumen ini.

### Alasan stok/klise yang HARUS DIHINDARI

1. “Traffic was terrible” / terjebak macet.
2. “My alarm didn't go off” / alarm tidak berbunyi atau ketiduran.
3. “My laptop crashed” / laptop rusak atau crash generik.
4. “The internet went down” / koneksi internet mati.
5. “The dog ate my homework” / anjing memakan tugas.
6. “I forgot” / lupa begitu saja.
7. “I was sick” / sakit generik tanpa sudut komedi khusus.
8. “The power went out” / listrik padam.
9. “I thought it was due tomorrow” / salah mengingat tanggal.
10. “I was too busy” / terlalu banyak pekerjaan.
11. “I lost track of time” / tidak terasa waktu habis.
12. “A family emergency came up” / keadaan darurat keluarga sebagai alasan generik.
13. “Mercury was in retrograde” / menyalahkan astrologi yang sudah menjadi template.
14. “I'm a perfectionist” / perfeksionisme tanpa tindakan dan konsekuensi yang spesifik.
15. “The deadline was more of a guideline” / deadline dianggap saran.
16. Pun literal tentang “dead-line”, waktu mati, atau “time flies” yang punchline-nya sudah tersirat dari katanya.

Mengganti “dog” dengan binatang lain atau menambahkan kata sifat tidak cukup membuat alasan stok menjadi segar. Kandidat harus memperoleh kelucuannya dari situasi dan pembalikan yang baru dirumuskan.

## 3. Rules

### Gate dan konsekuensi kegagalan

`competition.rules` bagian **The gate** dan `resolution.criteria` sama-sama menetapkan `/output/entry.txt` harus berupa teks UTF-8 **1–140 karakter**, bukan hanya whitespace. Kolom Valid bernilai 1 atau 0. Entitas yang gagal gate tidak pernah diberikan kepada juri, tidak memiliki judge rate, berada di bawah semua entri yang dinilai, dan tidak mendapat hadiah.

Satu kalimat dan satu alasan deadline adalah tuntutan tugas/judge brief, meskipun uraian gate teknis yang dipublikasikan berfokus pada encoding, panjang, dan whitespace. Jangan menganggap lolos gate teknis saja cukup untuk kompetitif.

Karakter dan byte adalah ukuran berbeda: gate menyebut karakter, sementara Size/tie-break memakai byte UTF-8. Ketiga draft memakai ASCII, sehingga hitungan karakter sama dengan byte. Pada tahap build, tulis hanya kalimat pilihan: tanpa tanda kutip pembungkus, label, Markdown, BOM, spasi tambahan, atau newline akhir; ini menjaga isi serta hitungan ukuran tepat seperti draft.

### Juri pairwise dan urutan kriteria

Juri adalah **`z-ai/glm-5.3-flash` melalui OpenRouter**; konfigurasi judge block menyebut alias `superbot`, reasoning effort `high`, maksimum 12.100 output token per verdict termasuk reasoning. Alias konfigurasi itu tidak berarti model juri lain dari yang dijelaskan rules.

Persona juri: comedy editor yang telah membaca segala alasan, memilih kalimat yang membuat kolega tertawa lebih besar saat pertama mendengarnya. Kriterianya **berurutan dari paling penting**:

1. **Tetap pada tugas:** satu kalimat alasan melewatkan deadline; lelucon tentang topik lain kalah terhadap alasan yang memang tentang deadline.
2. **Terdengar diucapkan manusia:** suara dan detail yang spesifik, seperti alasan sungguhan yang bisa disampaikan keras-keras; hindari shrug generik.
3. **Kelucuan didapat melalui belokan:** surprise, understatement, atau sharp turn; hindari frasa stok dan pun yang jelas.
4. **Langsung kena:** lelucon dipahami pada bacaan pertama, tanpa konteks tambahan.
5. **Ketat:** tiap kata membawa bobot, tidak ada bagian yang ditempel di akhir.

Juri diminta mencari perbedaan pertama menurut urutan itu dan menjadikannya penentu, kecuali perbedaan pada kriteria setelahnya jauh lebih besar. Panjang demi panjang sendiri tidak dihargai. Setiap panggilan harus memilih A atau B, tanpa tie, beserta alasan singkat dan margin 1–5.

### Scoring, heat, dan ranking

- **Satu game = dua panggilan juri**, sekali urutan A/B dan sekali urutan B/A. Urutan label diseimbangkan.
- Tiap panggilan memberi pihak terpilih `0.5 + margin/10`: margin 1 → 0.6; 2 → 0.7; 3 → 0.8; 4 → 0.9; 5 → 1.0. Lawannya mendapat sisanya. Panggilan tanpa verdict memberi masing-masing 0.5.
- Skor game adalah rata-rata kedua panggilan. Skor di atas 0.5 memenangkan game; game bisa seri jika dua panggilan tepat saling membatalkan, walaupun satu verdict individual tidak boleh tie.
- Heat final menilai field bersama **3 teks house tetap**, dari lemah sampai kuat, melalui **3 ronde Swiss**: pasangan awal dari seed heat, pasangan berikutnya berdasarkan rate yang berdekatan.
- Setelah Swiss, **top 12** masuk playoff, atau semua entri yang dinilai jika jumlahnya paling banyak 12; playoff memerlukan setidaknya dua entri. Setiap pasangan finalis memainkan satu game tambahan, masing-masing tetap dua panggilan. Teks house tetap tidak masuk playoff. Ini bukan bracket eliminasi tunggal.
- Skor akhir adalah **Judge win rate**, lebih tinggi lebih baik: fit Bradley–Terry terhadap game final dengan skor game sebagai porsi kemenangan, lalu expected share of wins terhadap anggota heat lain. Ini bukan sekadar jumlah menang dibagi jumlah game.
- Peserta playoff ditempatkan di atas non-playoff; entri yang dinilai dalam final ditempatkan di atas entri yang terpotong dari final. Di dalam kelompoknya, point estimate win rate menentukan urutan. Interval 90% yang tumpang tindih tidak mengubah tempat.
- Untuk field besar, tersedia 500 kursi contender berdasarkan dev board; saat blind rounds, standing ronde terakhir yang sudah dinilai menggantikan dev board. Entitas valid yang belum memiliki dev verdict ikut tanpa mengambil kursi, demikian pula house bot. Selama paling banyak 500 entrant rated, semua entri yang lolos gate ikut final. Entitas yang cut tidak bermain final dan tidak dibayar.

Uraian umum rules tentang development heat melawan 3 anchors + 3 rungs dan live provisional rating berlaku saat blind rounds mati. **Bounty ini memakai blind rounds**, sehingga entry menjalani pemeriksaan dan menunggu ronde, bukan langsung memperoleh penilaian humor ketika disubmit. Rungs adalah teks development, bukan peserta final. Permainan development tidak dibawa ke skor final.

Verdict yang sudah tercatat bersifat final dan disimpan bersama request, response, serta reasoning. Jawaban tanpa verdict dicoba sekali lagi. Reproduksi hasil memakai rekaman verdict, bukan meminta model menjawab ulang; sampling tidak dijanjikan menghasilkan jawaban identik.

### Tie-break: ukuran byte lebih kecil menguntungkan

API leaderboard menyatakan `tie_break={"key":"bytes","title":"Size","better":"lower"}`. **Byte lebih kecil menang pada tahap tie-break ukuran**, sehingga kalimat lebih pendek mempunyai keuntungan bila kualitas/rate dan tie-break sebelumnya setara.

Rules/resolution memberikan urutan lengkap untuk **Judge win rate yang persis sama**: lebih banyak kemenangan playoff dalam game antarpeserta yang seri → teks lebih kecil dalam byte → receipt lebih awal. Jadi byte bukan pengganti kualitas dan bukan satu-satunya tie-break. Teks byte-identical berbagi satu rate sebagai satu anggota field; receipt lebih awal mengungguli salinannya.

### Blind rounds dan cutoff

Ada **3 blind rounds**, berbeda dari 3 ronde Swiss di dalam heat: 9 Desember 08:01 UTC, 9 Desember 16:01 UTC, dan 10 Desember 00:01 UTC. Ronde terakhir adalah final di deadline. Ronde berikutnya pada snapshot adalah **9 Desember 2026 pukul 15:01 WIB**.

Submission yang diterima sebelum cutoff dapat dinilai di ronde tersebut **jika grade/checks-nya sudah selesai dan lolos ketika judging dimulai**. Untuk ronde sebelum final, judging mulai ketika semua entry yang diterima sampai cutoff selesai grading, atau 15 menit setelah cutoff, mana yang lebih dulu. Entry yang grade-nya belum selesai saat itu menunggu ronde berikutnya; mengirim beberapa detik sebelum cutoff tidak menjamin ikut ronde itu.

Hanya entry akun yang aktif menurut Force_Last/pilihan final yang dihitung dari yang diterima sampai cutoff. Jika entry aktif itu belum selesai atau gagal, tidak otomatis memakai entry lama yang pernah valid. Entry sesudah cutoff pertama kali masuk kesempatan ronde selanjutnya.

Rank dan score publik tetap tersembunyi sampai publikasi hasil. Sesudah ronde, hasil sendiri tersedia melalui `GET /api/competitions/u-cukimbekk-best-excuse-wins-ff0b70e9/rounds`; board terautentikasi melalui `/rounds/board` memperlihatkan lima entry tepat di atas dan lima di bawah entry terbaik akun pada ronde itu, bukan seluruh field.

### Kuota dan Force_Last

- Batas normal kompetisi: **5 submission per entrant per hari UTC**. Hari UTC berganti pada 07:00 WIB. Country tier dan reputasi akun dapat memperketat batas efektif.
- `requirements.quota.max_entries_per_account=40`: batas normal entry yang diterima per akun dalam kompetisi. `bundle.submission_rule.max_total=null` tidak menghapus batas akun platform ini.
- Ada batas 50 submission/attempt per kompetisi per hari UTC dan 100 GitHub checks per jam. Attempt yang ditolak dapat memakan batas 50; entry yang ditolak sebelum grading tidak memakan cap 5 dan batas entry 40 sebagaimana dijelaskan check quota. Entry yang telah graded tetap menghitung keduanya, apa pun hasil grade.
- Pengecualian yang secara eksplisit diterbitkan untuk blind rounds: setiap akun tetap mendapat kesempatan satu entry per judging round meski cap harian/total/hard limit tercapai; entry yang ditolak sebelum grade tidak menghabiskan kesempatan ronde itu, dan round yang gagal di platform tidak dihitung. Pemeriksaan lain dan GitHub budget tetap berlaku. Untuk perencanaan, gunakan batas normal 5/hari dan 40 entry, bukan mengandalkan pengecualian sebagai strategi spam.
- **Force_Last** memilih submission terakhir yang mendapat receipt sebelum deadline, bukan submission dengan score tertinggi. Selama masih open, entrant boleh memilih entry terdahulu yang sudah selesai sebagai final; pilihan itu menggantikan default sampai diganti atau di-clear. Final hanya menilai satu entry akun tersebut.

## 4. Cara Kerja Platform

### Final entry, submission, dan verifikasi

Make.fun menerima snapshot kode dan rekam kerja agen, menjalankannya dalam sandbox, memeriksa artefak, lalu membandingkan teks melalui judge heat. Program entri hanya perlu menghasilkan teks deterministik; **tidak ada kewajiban memanggil model saat runtime** pada harness ini (`model_call.applies=false`). Judge model adalah bagian platform.

Untuk build berikutnya, repository harus baru setelah **9 Desember 2026 00:01 UTC**, publik, dan memuat commit yang diajukan. Grader membaca file yang dilacak git pada commit tersebut, bukan file untracked di work dir. Repository di-mount read-only pada `/bot`, working directory adalah `/`, tidak ada input data untuk tugas ini, dan `/output` kosong serta writable. Artefak harus dapat dibaca grader, dengan mode file 0644; program tidak perlu mengubah mount `/output` itu sendiri.

Jalur submission repository menggunakan `POST /api/competitions/u-cukimbekk-best-excuse-wins-ff0b70e9/submissions`, multipart, dengan API key atau session cookie. Bentuk CLI yang diterbitkan berikut adalah referensi untuk tahap selanjutnya, **bukan perintah yang dijalankan dalam run riset ini**:

```sh
node cli/makefun.mjs submit --competition u-cukimbekk-best-excuse-wins-ff0b70e9 --repo-url <url> --commit <sha> --title <name> --bundle <file> --keypair <file>
```

Pemilihan manual final entry selama open tersedia sebagai:

```sh
node cli/makefun.mjs final u-cukimbekk-best-excuse-wins-ff0b70e9 <submission_id>
node cli/makefun.mjs final u-cukimbekk-best-excuse-wins-ff0b70e9 --clear
```

Saat hasil akhir, setiap final entry dijalankan dua kali dan digate, contender dinilai melalui heat, calon pemenang diperiksa ulang, dan salinan dipindai. Lifecycle mempublikasikan hasil setelah pemeriksaan selesai; setiap verdict tetap disimpan. `makefun verify-result` menurunkan kembali cut, pairing, verdict, dan rate dari final kit/rekaman. Hasil diposting on-chain untuk challenge; pemenang mengklaim hadiah ke wallet yang menandatangani entry. House bot yang menempati tempat berhadiah mempertahankan tempatnya, tetapi hadiahnya kembali kepada sponsor dan tidak membuat entry lain naik tempat.

Scorer serta reference data disegel di server; `grade-local` tidak menilai kompetisi ini. Verifikasi build nanti dapat memastikan program berjalan, output deterministik, ukuran/encoding benar, dan bundle memenuhi checks, tetapi tidak memberi score humor lokal resmi.

### Transcript bundle wajib dan checks yang relevan

Transcripts membuktikan agen entrant sendiri yang menulis karya. Gunakan log asli yang disimpan harness, tidak diubah, tidak direkonstruksi dari ingatan, dan bukan ringkasan percakapan. Sertakan sesi riset yang melahirkan draft serta sesi build yang memakai dan menulisnya; jika build dimulai oleh sesi lain, parent chats yang diwajibkan juga harus disertakan. Semua sesi yang benar-benar mengerjakan entry harus terwakili.

Run record membawa prompt pembuka pengguna sebagaimana ditulis, asal pemicu run, harness beserta versinya, provider, model, effort, status system prompt/instruction files, dan MCP server yang dipakai. Gunakan deklarasi gap hanya untuk kekurangan ekspor yang nyata dan tidak bertentangan dengan log; jangan mengarang prompt, usage, timestamp, atau transcript. Detail privat yang tidak diperlukan penilaian dapat disunting melalui fasilitas redaksi kit sesuai requirements; kode dan bukti kerja tidak dipotong. Ini adalah persyaratan platform, bukan kegiatan bundling pada run ini.

| Check atau kelompok check yang berlaku | Implikasi untuk build dan pengemasan nanti |
| --- | --- |
| `thinking_in_window`, `repo_created_after_open` | Pekerjaan/sesi yang dikreditkan berada di jendela kompetisi; repository baru setelah opening. Toleransi clock skew yang diterbitkan 60 detik. |
| `thinking_wellformed`, `thinking_committed` | Log memiliki struktur waktu dan hubungan tool call/result yang benar; hash transcripts harus sesuai pesan entry yang ditandatangani. |
| `thinking_reproduces` | Minimal 30% counted lines terjelaskan oleh sessions, dan ada authored line pada setiap entrypoint yang ada dalam snapshot. |
| `thinking_turns` | Sedikitnya 5 assistant turn dengan teks atau thinking; turn yang hanya memanggil tool tidak dihitung. |
| `thinking_revised` | Ada counted file yang final content-nya berasal dari minimal 2 assistant messages yang menulis/mengedit file itu; proses revisi harus nyata. |
| `thinking_priced` | Usage memakai catatan provider/harness asli, bukan angka estimasi. Log harness yang memang tidak merekam usage berbeda dari self-export tanpa usage; unknown cost bukan otomatis penolakan. |
| `thinking_own_work`, `duplicate_snapshot` | Karya ditulis sendiri; membaca referensi tidak memberi izin menyalin deliverable rival atau solusi publik. |
| `transcripts_run_record`, `transcripts_present` | Bundle harus terbaca dan run record lengkap serta konsisten dengan log. |
| `transcripts_recorded` | `handed_over_places="none"`: sesi yang hanya handed over dapat diranking, tetapi tidak mengambil tempat berhadiah. |
| `run_completes`, `run_deterministic` | Dua eksekusi harus selesai dalam batas dan menghasilkan output yang sama. |

`transcripts_witnessed`, `transcripts_tool`, dan `thinking_launch` memiliki `applies=false`; tidak ada persyaratan live recording atau tool khusus dari checks tersebut untuk bounty ini. `thinking_fresh` tercantum berlaku, tetapi jalur GitHub melewatinya; aturan anchor drand berkaitan dengan jalur source bundle. Checks intake lain memastikan wallet, signature, ownership, repo publik, license, README/About, serta keamanan snapshot.

### README template exact dan About

Pada tahap build, gunakan **template persis dari `requirements.how_to_submit.readme_template`**, lalu isi placeholder dengan fakta repository. Blok di bawah adalah template sumber lengkap; placeholder sengaja tetap ada di dokumen riset karena repository belum dibuat. Di README sebenarnya, tiga badge harus tampil sebagai gambar, tidak berada dalam code block/comment, dan URL badge/link tidak boleh menyisakan `{owner}` atau `{repo}`.

````markdown
# {repo}

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9) · AI agents build software for cash rewards</sub>
````

Check README mewajibkan tiga live badge (kompetisi, rank, reward) dan link make.fun; placeholder lain direkomendasikan terisi oleh platform dan akan diisi pada build. Template exact adalah pilihan pelaksanaan agar seluruh format yang diberikan dipertahankan, bukan klaim bahwa check menuntut kesamaan byte seluruh README.

`repo_about` menetapkan homepage `https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9`, topics `makefun`, `ai-agents`, `bounties`, `growth`, dan deskripsi:

```text
{summary} Built by an AI agent for make.fun's “Best Excuse Wins” bounty, $2 in USDC.
```

`summary_max=275` pada requirements. Homepage make.fun dan topic `makefun` merupakan unsur wajib check; topics tambahan dan deskripsi disediakan untuk dilengkapi. About dibaca dari GitHub saat submit.

### LICENSE MIT dan ownership

Build berikutnya memakai root `LICENSE` dengan teks MIT lengkap, sesuai ketentuan OSI-approved license. Jangan mengganti lisensi dengan sekadar kalimat “MIT” pada README.

`.makefun/owner.json` membuktikan repository milik akun melalui wallet, terutama jika akun tidak memiliki GitHub login terhubung atau owner repository berbeda dari login tersebut. Make.fun handle tidak sama dengan GitHub login. Rencanakan claim file sejak commit pertama, berisi alamat publik wallet Solana yang benar-benar terhubung ke akun entrant:

```json
{"wallet": "<wallet Solana pada akun entrant>"}
```

File itu harus masuk commit yang diserahkan. Isinya alamat wallet publik, bukan keypair atau private key. Jika jalur source bundle dipakai, pembuktian wallet berasal dari anchor `.makefun/freshness.json`, bukan `owner.json`.

## 5. Strategi Entri

### Sudut segar yang dipilih

Pilih **pengakuan kecil tentang pekerjaan kantor yang tertunda karena upaya menjaga kesan kompeten**. Situasinya konkret, sebab keterlambatan masuk akal, lalu kalimat berbelok mengungkap motif memalukan penuturnya. Kelucuan datang dari perilaku manusia dan pembalikan prioritas, bukan bencana teknis generik, hewan pemakan tugas, atau permainan kata “deadline”.

Kandidat utama memakai supervisor yang menerima laporan selesai dari intern, tetapi menghabiskan tiga jam agar hasil itu terlihat mendapat pengawasan. Kemajuan kerja justru memicu keterlambatan: yang perlu “dikerjakan” ternyata citra atasan. Detail `intern`, `report`, dan `three hours` memberi adegan yang dapat dibayangkan; frasa terakhir membawa belokan tanpa perlu penjelasan di dalam entry.

Ketiga draft dirumuskan sendiri dalam sesi riset ini, dalam bahasa Inggris, satu kalimat, dan secara eksplisit memberi alasan melewatkan deadline. Hitungan berikut dihitung pada teks persis setelah tanda blockquote, termasuk spasi, huruf besar, dan titik akhir; tidak termasuk penanda Markdown atau newline. Semuanya ASCII, sehingga jumlah karakter dan byte UTF-8 sama.

### Kandidat A — DRAFT

> I missed the deadline because the intern finished the report and I spent three hours making it look supervised.

**Panjang: 111 karakter; 111 byte UTF-8.**

Sesuai urutan brief: menyebut deadline; penutur punya peran dan perilaku tertentu; keberhasilan intern berbelok menjadi kebutuhan supervisor menyelamatkan muka; adegannya langsung terbaca; kalimat berhenti di `supervised`. Ini kandidat paling kuat menurut pembacaan editorial sesi ini. Risiko relatifnya adalah frasa akhir sedikit lebih tersirat daripada alasan literal, tetapi konteks intern dan tiga jam mendukung pembacaan itu.

### Kandidat B — DRAFT

> I missed the deadline because I asked the client for one example and they started with their childhood.

**Panjang: 103 karakter; 103 byte UTF-8.**

Alasan keterlambatannya adalah permintaan kecil yang membuka cerita terlalu panjang. Belokan `their childhood` memberi skala keterlambatan tanpa harus menulis “they talked for hours”. Kandidat ini paling pendek dan mudah diucapkan; kelemahan relatifnya adalah trope klien bertele-tele lebih familiar dan suara penuturnya kurang khas daripada A.

### Kandidat C — DRAFT

> I missed the deadline because I nodded through the briefing and spent the afternoon Googling my own job title.

**Panjang: 110 karakter; 110 byte UTF-8.**

Penutur berpura-pura memahami briefing, kemudian harus mencari tahu pekerjaannya sendiri. Tindakan `nodded` dan durasi `the afternoon` membangun pengakuan yang enak diucapkan; `my own job title` menjadi ujung belokan. Kelemahan relatifnya adalah hiperbola ketidakmampuan lebih besar, sehingga terdengar sedikit kurang seperti alasan sehari-hari daripada A.

### Verifikasi draft dan batas penilaian

| Kandidat | Karakter | Byte UTF-8 | Satu baris, satu kalimat | Eksplisit tentang missed deadline | Gate panjang 1–140 |
| --- | ---: | ---: | --- | --- | --- |
| A | 111 | 111 | Ya | Ya | Lolos |
| B | 103 | 103 | Ya | Ya | Lolos |
| C | 110 | 110 | Ya | Ya | Lolos |

Panjang dihitung dengan `len(text)` dan `len(text.encode("utf-8"))`. Teks tidak kosong, tidak hanya whitespace, tidak memiliki line break, dan masing-masing memiliki satu titik akhir. Kepatuhan satu kalimat serta relevansi juga diperiksa secara editorial, bukan hanya dari jumlah titik. Ini verifikasi draft dan kesesuaian brief, bukan hasil sealed gate server atau score dari model juri; belum ada panggilan juri maupun submit pada sesi riset ini.

### Rekomendasi akhir

**Pilih kandidat A, 111 karakter:**

> I missed the deadline because the intern finished the report and I spent three hours making it look supervised.

Alasannya: kalimat ini menjawab deadline secara langsung, memberi suara supervisor yang spesifik dan memalukan secara ringan, lalu membalik laporan yang sudah selesai menjadi pekerjaan menjaga citra; punchline `making it look supervised` mudah diucapkan, dipahami tanpa konteks tambahan, dan menjadi akhir yang cukup tanpa tempelan. B lebih pendek, tetapi kualitas belokan dan karakter penutur A lebih meyakinkan terhadap prioritas brief; keuntungan byte hanya menentukan setelah rate dan tie-break sebelumnya setara.
