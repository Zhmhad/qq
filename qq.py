```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const fasilitas_favorit());
}

class fasilitas_favorit extends StatelessWidget {
  const fasilitas_favorit({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Fasilitas Belajar',
      theme: ThemeData(
        primarySwatch: Colors.blue,
        scaffoldBackgroundColor: const Color(0xFFF5F7FB),
      ),
      home: const FasilitasBelajarPage(),
    );
  }
}

class FasilitasBelajarPage extends StatefulWidget {
  const FasilitasBelajarPage({super.key});

  @override
  State<FasilitasBelajarPage> createState() => _FasilitasBelajarPageState();
}

class _FasilitasBelajarPageState extends State<FasilitasBelajarPage> {
  Map<String, bool> fasilitas = {
    'Video Pembelajaran': false,
    'Modul PDF': false,
    'Forum Diskusi': false,
    'Kuis Online': false,
    'Ruang Kelas': false,
    'Proyektor': false,
  };

  String? metodePembelajaran;

  // VOLUME VIDEO (Slider)
  double volumeVideo = 50;

  // WAKTU BELAJAR (RangeSlider) - dalam jam (0 - 24)
  RangeValues waktuBelajar = const RangeValues(8, 12);

  // PENGATURAN NOTIFIKASI (SwitchListTile)
  bool notifikasiAktif = true;
  bool suaraNotifikasiAktif = true;
  bool modeGelap = false;

  // DATA TOPIK PEMBELAJARAN (DEFAULT)
  final List<String> daftarTopik = [
    'AI',
    'Cyber Security',
    'Data Science',
    'Mobile',
  ];

  // DATA TOPIK FAVORIT TAMBAHAN BERDASARKAN TOPIK YANG DIMINATI
  final Map<String, List<String>> topikTambahan = {
    'AI': [
      'Machine Learning',
      'Deep Learning',
      'NLP',
      'Computer Vision',
    ],
    'Cyber Security': [
      'Network Security',
      'Ethical Hacking',
      'Cryptography',
      'Digital Forensics',
    ],
    'Data Science': [
      'Data Analysis',
      'Data Visualization',
      'Big Data',
      'Statistics',
    ],
    'Mobile': [
      'Flutter',
      'Android Development',
      'iOS Development',
      'UI/UX Design',
    ],
  };

  // DATA KATEGORI MATERI
  final List<String> daftarKategoriMateri = [
    'Pemrograman',
    'Jaringan Komputer',
    'Basis Data',
    'Kecerdasan Buatan',
  ];

  // DATA DETAIL MATERI BERDASARKAN KATEGORI
  final Map<String, Map<String, String>> detailMateri = {
    'Pemrograman': {
      'judul': 'Modul Dasar Pemrograman',
      'deskripsi':
          'Membahas logika pemrograman, struktur data, algoritma, dan konsep OOP.',
      'file': 'modul_pemrograman.pdf',
    },
    'Jaringan Komputer': {
      'judul': 'Modul Jaringan Komputer',
      'deskripsi':
          'Membahas model OSI/TCP-IP, pengalamatan IP, routing, dan switching.',
      'file': 'modul_jaringan_komputer.pdf',
    },
    'Basis Data': {
      'judul': 'Modul Basis Data',
      'deskripsi':
          'Membahas perancangan ERD, normalisasi, SQL, dan manajemen transaksi.',
      'file': 'modul_basis_data.pdf',
    },
    'Kecerdasan Buatan': {
      'judul': 'Modul Kecerdasan Buatan',
      'deskripsi':
          'Membahas pencarian, representasi pengetahuan, machine learning, dan neural network.',
      'file': 'modul_kecerdasan_buatan.pdf',
    },
  };

  // Topik pembelajaran (ChoiceChip - pilih satu)
  String? topikPembelajaran;

  // Topik pembelajaran favorit (FilterChip - pilih banyak)
  final Set<String> topikFavorit = {};

  // Kategori materi (DropdownButtonFormField)
  String? kategoriMateri;

  // Tindakan terakhir terhadap materi (PopupMenuButton)
  String? tindakanTerakhir;

  // Daftar tambahan sesuai topik yang sedang dipilih
  List<String> get favoritTambahan {
    if (topikPembelajaran == null) return [];
    return topikTambahan[topikPembelajaran] ?? [];
  }

  // Hapus pilihan favorit tambahan yang tidak sesuai topik aktif
  void bersihkanFavoritTambahan() {
    final Set<String> semuaTambahan =
        topikTambahan.values.expand((list) => list).toSet();

    topikFavorit.removeWhere(
      (item) =>
          semuaTambahan.contains(item) && !favoritTambahan.contains(item),
    );
  }

  // Format jam menjadi HH:00
  String formatJam(double jam) {
    return '${jam.round().toString().padLeft(2, '0')}:00';
  }

  // Ikon volume sesuai level
  IconData get ikonVolume {
    if (volumeVideo == 0) return Icons.volume_off;
    if (volumeVideo < 50) return Icons.volume_down;
    return Icons.volume_up;
  }

  // Aksi terhadap materi sesuai kategori yang dipilih
  void jalankanTindakan(String tindakan) {
    if (kategoriMateri == null || fasilitas['Modul PDF'] != true) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Aktifkan Modul PDF dan pilih kategori materi.'),
        ),
      );
      return;
    }

    final Map<String, String> materi = detailMateri[kategoriMateri]!;

    setState(() {
      tindakanTerakhir = '$tindakan - $kategoriMateri';
    });

    if (tindakan == 'Lihat Detail') {
      showDialog(
        context: context,
        builder: (context) {
          return AlertDialog(
            title: Text(
              materi['judul']!,
              style: const TextStyle(
                fontWeight: FontWeight.bold,
                color: Colors.blue,
              ),
            ),
            content: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'Kategori:',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
                Text(kategoriMateri!),
                const SizedBox(height: 12),
                const Text(
                  'Deskripsi:',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
                Text(materi['deskripsi']!),
                const SizedBox(height: 12),
                const Text(
                  'File:',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
                Text(materi['file']!),
              ],
            ),
            actions: [
              TextButton(
                onPressed: () => Navigator.pop(context),
                child: const Text('Tutup'),
              ),
            ],
          );
        },
      );
    } else if (tindakan == 'Unduh Materi') {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Mengunduh ${materi['file']}...'),
        ),
      );
    } else if (tindakan == 'Bagikan Materi') {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Membagikan materi ${materi['judul']}...'),
        ),
      );
    }
  }

  // WIDGET POPUPMENUBUTTON TINDAKAN MATERI
  Widget buildTindakanMenu() {
    final bool aktif = kategoriMateri != null && fasilitas['Modul PDF'] == true;

    return PopupMenuButton<String>(
      enabled: aktif,
      tooltip: aktif
          ? 'Tindakan materi $kategoriMateri'
          : 'Pilih kategori materi terlebih dahulu',
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
      ),
      onSelected: jalankanTindakan,
      itemBuilder: (context) => const [
        PopupMenuItem<String>(
          value: 'Lihat Detail',
          child: Row(
            children: [
              Icon(Icons.visibility, color: Colors.blue),
              SizedBox(width: 10),
              Text('Lihat Detail'),
            ],
          ),
        ),
        PopupMenuItem<String>(
          value: 'Unduh Materi',
          child: Row(
            children: [
              Icon(Icons.download, color: Colors.blue),
              SizedBox(width: 10),
              Text('Unduh Materi'),
            ],
          ),
        ),
        PopupMenuItem<String>(
          value: 'Bagikan Materi',
          child: Row(
            children: [
              Icon(Icons.share, color: Colors.blue),
              SizedBox(width: 10),
              Text('Bagikan Materi'),
            ],
          ),
        ),
      ],
      child: Container(
        padding: const EdgeInsets.symmetric(
          horizontal: 16,
          vertical: 12,
        ),
        decoration: BoxDecoration(
          color:
              aktif ? Colors.blue.withOpacity(0.12) : Colors.grey.shade200,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(
            color: aktif ? Colors.blue : Colors.grey.shade400,
            width: 1.5,
          ),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              Icons.more_vert,
              color: aktif ? Colors.blue : Colors.grey,
            ),
            const SizedBox(width: 8),
            Text(
              'Pilih Tindakan',
              style: TextStyle(
                fontWeight: FontWeight.bold,
                color: aktif ? Colors.blue : Colors.grey,
              ),
            ),
          ],
        ),
      ),
    );
  }

  // BAGIAN VOLUME VIDEO (SLIDER) DAN WAKTU BELAJAR (RANGE SLIDER)
  // (muncul hanya saat Video Pembelajaran dipilih)
  Widget buildVideoSection() {
    return AnimatedSize(
      duration: const Duration(milliseconds: 300),
      curve: Curves.easeInOut,
      alignment: Alignment.topCenter,
      child: fasilitas['Video Pembelajaran'] != true
          ? const SizedBox(width: double.infinity)
          : Container(
              width: double.infinity,
              margin: const EdgeInsets.only(top: 10, bottom: 4),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: Colors.blue.withOpacity(0.06),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  // VOLUME VIDEO
                  const Text(
                    'Volume Video',
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.bold,
                      color: Colors.blue,
                    ),
                  ),
                  const SizedBox(height: 5),
                  Row(
                    children: [
                      Icon(ikonVolume, color: Colors.blue),
                      Expanded(
                        child: Slider(
                          value: volumeVideo,
                          min: 0,
                          max: 100,
                          divisions: 20,
                          label: '${volumeVideo.round()}%',
                          activeColor: Colors.blue,
                          onChanged: (value) {
                            setState(() {
                              volumeVideo = value;
                            });
                          },
                        ),
                      ),
                      SizedBox(
                        width: 45,
                        child: Text(
                          '${volumeVideo.round()}%',
                          textAlign: TextAlign.end,
                          style: const TextStyle(
                            fontWeight: FontWeight.bold,
                            color: Colors.blue,
                          ),
                        ),
                      ),
                    ],
                  ),

                  const SizedBox(height: 10),
                  const Divider(),
                  const SizedBox(height: 10),

                  // WAKTU BELAJAR
                  const Text(
                    'Waktu Belajar',
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.bold,
                      color: Colors.blue,
                    ),
                  ),
                  const SizedBox(height: 5),
                  Text(
                    'Tentukan rentang waktu belajar Anda: '
                    '${formatJam(waktuBelajar.start)} - '
                    '${formatJam(waktuBelajar.end)}',
                    style: const TextStyle(
                      color: Colors.grey,
                      fontSize: 13,
                    ),
                  ),
                  RangeSlider(
                    values: waktuBelajar,
                    min: 0,
                    max: 24,
                    divisions: 24,
                    labels: RangeLabels(
                      formatJam(waktuBelajar.start),
                      formatJam(waktuBelajar.end),
                    ),
                    activeColor: Colors.blue,
                    onChanged: (values) {
                      setState(() {
                        waktuBelajar = values;
                      });
                    },
                  ),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        'Mulai: ${formatJam(waktuBelajar.start)}',
                        style: const TextStyle(
                          fontWeight: FontWeight.bold,
                          color: Colors.blue,
                          fontSize: 13,
                        ),
                      ),
                      Text(
                        'Selesai: ${formatJam(waktuBelajar.end)}',
                        style: const TextStyle(
                          fontWeight: FontWeight.bold,
                          color: Colors.blue,
                          fontSize: 13,
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 5),
                  Text(
                    'Durasi: ${(waktuBelajar.end - waktuBelajar.start).round()} jam',
                    style: const TextStyle(
                      color: Colors.grey,
                      fontSize: 13,
                    ),
                  ),
                ],
              ),
            ),
    );
  }

  // BAGIAN TINDAKAN MATERI DI DALAM FASILITAS MODUL PDF
  // (muncul hanya saat Modul PDF dipilih, terhubung dengan kategori materi)
  Widget buildModulPdfSection() {
    return AnimatedSize(
      duration: const Duration(milliseconds: 300),
      curve: Curves.easeInOut,
      alignment: Alignment.topCenter,
      child: fasilitas['Modul PDF'] != true
          ? const SizedBox(width: double.infinity)
          : Container(
              width: double.infinity,
              margin: const EdgeInsets.only(top: 10, bottom: 4),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: Colors.blue.withOpacity(0.06),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    'Tindakan Materi Pembelajaran',
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.bold,
                      color: Colors.blue,
                    ),
                  ),
                  const SizedBox(height: 5),
                  if (kategoriMateri == null)
                    const Text(
                      'Pilih kategori materi pada menu Kategori Materi '
                      'terlebih dahulu untuk menggunakan menu tindakan.',
                      style: TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    )
                  else ...[
                    Text(
                      'Kategori: $kategoriMateri',
                      style: const TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),
                    const SizedBox(height: 10),
                    Row(
                      children: [
                        const Icon(
                          Icons.picture_as_pdf,
                          color: Colors.blue,
                          size: 30,
                        ),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                detailMateri[kategoriMateri]!['judul']!,
                                style: const TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                detailMateri[kategoriMateri]!['file']!,
                                style: const TextStyle(
                                  color: Colors.grey,
                                  fontSize: 12,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ],
                  const SizedBox(height: 12),
                  buildTindakanMenu(),
                  if (tindakanTerakhir != null) ...[
                    const SizedBox(height: 12),
                    Text(
                      'Tindakan terakhir: $tindakanTerakhir',
                      style: const TextStyle(
                        color: Colors.blue,
                        fontWeight: FontWeight.bold,
                        fontSize: 13,
                      ),
                    ),
                  ],
                ],
              ),
            ),
    );
  }

  Widget buildFilterChip(String topik) {
    final bool isSelected = topikFavorit.contains(topik);

    return FilterChip(
      label: Text(
        topik,
        style: TextStyle(
          color: isSelected ? Colors.white : Colors.black87,
          fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
        ),
      ),
      selected: isSelected,
      selectedColor: Colors.blue,
      backgroundColor: Colors.grey.shade200,
      checkmarkColor: Colors.white,
      onSelected: (selected) {
        setState(() {
          if (selected) {
            topikFavorit.add(topik);
          } else {
            topikFavorit.remove(topik);
          }
        });
      },
    );
  }

  // WIDGET SWITCHLISTTILE
  Widget switchTile({
    required String title,
    required String subtitle,
    required IconData icon,
    required bool value,
    required ValueChanged<bool> onChanged,
  }) {
    return AnimatedContainer(
      duration: const Duration(milliseconds: 250),
      decoration: BoxDecoration(
        color: value ? Colors.blue.withOpacity(0.12) : Colors.transparent,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(
          color: value ? Colors.blue : Colors.transparent,
          width: 1.5,
        ),
      ),
      child: SwitchListTile(
        contentPadding: const EdgeInsets.symmetric(
          horizontal: 8,
          vertical: 4,
        ),
        title: Text(
          title,
          style: TextStyle(
            fontWeight: value ? FontWeight.bold : FontWeight.normal,
            color: value ? Colors.blue : Colors.black87,
          ),
        ),
        subtitle: Text(subtitle),
        secondary: Icon(
          icon,
          size: 30,
          color: value ? Colors.blue : Colors.grey,
        ),
        value: value,
        activeColor: Colors.blue,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
        ),
        onChanged: (nilai) {
          setState(() {
            onChanged(nilai);
          });
        },
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          'Kebutuhan Fasilitas Belajar',
          style: TextStyle(
            color: Colors.white,
            fontWeight: FontWeight.bold,
          ),
        ),
        backgroundColor: Colors.blue,
        centerTitle: true,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Form Kebutuhan Belajar',
              style: TextStyle(
                fontSize: 23,
                fontWeight: FontWeight.bold,
                color: Colors.blue,
              ),
            ),

            const SizedBox(height: 8),

            const Text(
              'Silakan pilih fasilitas dan metode pembelajaran '
              'yang paling sesuai dengan kebutuhan Anda.',
              style: TextStyle(
                fontSize: 14,
                color: Colors.grey,
              ),
            ),

            const SizedBox(height: 25),

            // FASILITAS BELAJAR
            Card(
              elevation: 3,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(15),
              ),
              child: Padding(
                padding: const EdgeInsets.all(15),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Fasilitas Belajar',
                      style: TextStyle(
                        fontSize: 18,
                        fontWeight: FontWeight.bold,
                      ),
                    ),

                    const SizedBox(height: 5),

                    const Text(
                      'Pilih fasilitas yang Anda butuhkan.',
                      style: TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),

                    const SizedBox(height: 15),

                    // VIDEO PEMBELAJARAN (DENGAN VOLUME & WAKTU BELAJAR)
                    fasilitasTile(
                      title: 'Video Pembelajaran',
                      subtitle: 'Akses video materi pembelajaran.',
                      icon: Icons.play_circle_fill,
                    ),

                    buildVideoSection(),

                    const Divider(),

                    // MODUL PDF (TERHUBUNG DENGAN KATEGORI MATERI)
                    fasilitasTile(
                      title: 'Modul PDF',
                      subtitle: 'Materi pembelajaran dalam bentuk PDF.',
                      icon: Icons.picture_as_pdf,
                    ),

                    buildModulPdfSection(),

                    const Divider(),

                    // FORUM DISKUSI
                    fasilitasTile(
                      title: 'Forum Diskusi',
                      subtitle: 'Diskusi bersama pengajar dan siswa.',
                      icon: Icons.forum,
                    ),

                    const Divider(),

                    // KUIS ONLINE
                    fasilitasTile(
                      title: 'Kuis Online',
                      subtitle: 'Latihan soal dan evaluasi pembelajaran.',
                      icon: Icons.quiz,
                    ),

                    const Divider(),

                    // RUANG KELAS
                    fasilitasTile(
                      title: 'Ruang Kelas',
                      subtitle: 'Fasilitas ruangan untuk belajar.',
                      icon: Icons.meeting_room,
                    ),

                    const Divider(),

                    // PROYEKTOR
                    fasilitasTile(
                      title: 'Proyektor',
                      subtitle: 'Media pendukung presentasi materi.',
                      icon: Icons.connected_tv,
                    ),
                  ],
                ),
              ),
            ),

            const SizedBox(height: 25),

            // METODE PEMBELAJARAN
            Card(
              elevation: 3,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(15),
              ),
              child: Padding(
                padding: const EdgeInsets.all(15),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Metode Pembelajaran',
                      style: TextStyle(
                        fontSize: 18,
                        fontWeight: FontWeight.bold,
                      ),
                    ),

                    const SizedBox(height: 5),

                    const Text(
                      'Pilih metode pembelajaran yang paling Anda sukai.',
                      style: TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),

                    const SizedBox(height: 15),

                    metodeTile(
                      title: 'Tatap Muka',
                      subtitle: 'Belajar langsung bersama pengajar.',
                      icon: Icons.people,
                    ),

                    const Divider(),

                    metodeTile(
                      title: 'Online',
                      subtitle: 'Belajar melalui internet.',
                      icon: Icons.laptop,
                    ),

                    const Divider(),

                    metodeTile(
                      title: 'Hybrid',
                      subtitle: 'Kombinasi belajar online dan tatap muka.',
                      icon: Icons.sync_alt,
                    ),
                  ],
                ),
              ),
            ),

            const SizedBox(height: 25),

            // TOPIK PEMBELAJARAN (CHOICE CHIP)
            Card(
              elevation: 3,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(15),
              ),
              child: Padding(
                padding: const EdgeInsets.all(15),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Topik Pembelajaran',
                      style: TextStyle(
                        fontSize: 18,
                        fontWeight: FontWeight.bold,
                      ),
                    ),

                    const SizedBox(height: 5),

                    const Text(
                      'Pilih satu topik pembelajaran utama.',
                      style: TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),

                    const SizedBox(height: 15),

                    Wrap(
                      spacing: 10,
                      runSpacing: 10,
                      children: daftarTopik.map((topik) {
                        final bool isSelected = topikPembelajaran == topik;

                        return ChoiceChip(
                          label: Text(
                            topik,
                            style: TextStyle(
                              color:
                                  isSelected ? Colors.white : Colors.black87,
                              fontWeight: isSelected
                                  ? FontWeight.bold
                                  : FontWeight.normal,
                            ),
                          ),
                          selected: isSelected,
                          selectedColor: Colors.blue,
                          backgroundColor: Colors.grey.shade200,
                          checkmarkColor: Colors.white,
                          onSelected: (selected) {
                            setState(() {
                              topikPembelajaran = selected ? topik : null;
                              bersihkanFavoritTambahan();
                            });
                          },
                        );
                      }).toList(),
                    ),
                  ],
                ),
              ),
            ),

            const SizedBox(height: 25),

            // TOPIK PEMBELAJARAN FAVORIT (FILTER CHIP)
            Card(
              elevation: 3,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(15),
              ),
              child: Padding(
                padding: const EdgeInsets.all(15),
                child: AnimatedSize(
                  duration: const Duration(milliseconds: 300),
                  curve: Curves.easeInOut,
                  alignment: Alignment.topCenter,
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Topik Pembelajaran Favorit',
                        style: TextStyle(
                          fontSize: 18,
                          fontWeight: FontWeight.bold,
                        ),
                      ),

                      const SizedBox(height: 5),

                      const Text(
                        'Pilih satu atau lebih topik favorit Anda.',
                        style: TextStyle(
                          color: Colors.grey,
                          fontSize: 13,
                        ),
                      ),

                      const SizedBox(height: 15),

                      // FAVORIT DEFAULT
                      Wrap(
                        spacing: 10,
                        runSpacing: 10,
                        children: daftarTopik
                            .map((topik) => buildFilterChip(topik))
                            .toList(),
                      ),

                      // FAVORIT TAMBAHAN (MUNCUL SESUAI TOPIK YANG DIMINATI)
                      if (favoritTambahan.isNotEmpty) ...[
                        const SizedBox(height: 20),
                        const Divider(),
                        const SizedBox(height: 10),
                        Text(
                          'Tambahan untuk $topikPembelajaran',
                          style: const TextStyle(
                            fontSize: 15,
                            fontWeight: FontWeight.bold,
                            color: Colors.blue,
                          ),
                        ),
                        const SizedBox(height: 5),
                        const Text(
                          'Rekomendasi topik yang sesuai dengan minat Anda.',
                          style: TextStyle(
                            color: Colors.grey,
                            fontSize: 13,
                          ),
                        ),
                        const SizedBox(height: 15),
                        Wrap(
                          spacing: 10,
                          runSpacing: 10,
                          children: favoritTambahan
                              .map((topik) => buildFilterChip(topik))
                              .toList(),
                        ),
                      ],
                    ],
                  ),
                ),
              ),
            ),

            const SizedBox(height: 25),

            // KATEGORI MATERI (DROPDOWNBUTTONFORMFIELD)
            Card(
              elevation: 3,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(15),
              ),
              child: Padding(
                padding: const EdgeInsets.all(15),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Kategori Materi',
                      style: TextStyle(
                        fontSize: 18,
                        fontWeight: FontWeight.bold,
                      ),
                    ),

                    const SizedBox(height: 5),

                    const Text(
                      'Pilih kategori materi pembelajaran. '
                      'Kategori ini menentukan materi pada menu tindakan '
                      'di fasilitas Modul PDF.',
                      style: TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),

                    const SizedBox(height: 15),

                    DropdownButtonFormField<String>(
                      value: kategoriMateri,
                      isExpanded: true,
                      decoration: InputDecoration(
                        labelText: 'Kategori Materi',
                        prefixIcon:
                            const Icon(Icons.category, color: Colors.blue),
                        filled: true,
                        fillColor: Colors.grey.shade100,
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                        ),
                        focusedBorder: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                          borderSide: const BorderSide(
                            color: Colors.blue,
                            width: 1.5,
                          ),
                        ),
                      ),
                      hint: const Text('Pilih kategori materi'),
                      items: daftarKategoriMateri.map((kategori) {
                        return DropdownMenuItem<String>(
                          value: kategori,
                          child: Text(kategori),
                        );
                      }).toList(),
                      onChanged: (value) {
                        setState(() {
                          kategoriMateri = value;
                          tindakanTerakhir = null;
                        });
                      },
                    ),
                  ],
                ),
              ),
            ),

            const SizedBox(height: 25),

            // PENGATURAN NOTIFIKASI (SWITCHLISTTILE)
            Card(
              elevation: 3,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(15),
              ),
              child: Padding(
                padding: const EdgeInsets.all(15),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Pengaturan Notifikasi',
                      style: TextStyle(
                        fontSize: 18,
                        fontWeight: FontWeight.bold,
                      ),
                    ),

                    const SizedBox(height: 5),

                    const Text(
                      'Atur notifikasi, suara, dan tampilan notifikasi.',
                      style: TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),

                    const SizedBox(height: 15),

                    // NOTIFIKASI
                    switchTile(
                      title: 'Notifikasi',
                      subtitle: notifikasiAktif ? 'Aktif' : 'Tidak Aktif',
                      icon: notifikasiAktif
                          ? Icons.notifications_active
                          : Icons.notifications_off,
                      value: notifikasiAktif,
                      onChanged: (nilai) {
                        notifikasiAktif = nilai;
                      },
                    ),

                    const Divider(),

                    // SUARA NOTIFIKASI
                    switchTile(
                      title: 'Suara Notifikasi',
                      subtitle: suaraNotifikasiAktif ? 'Aktif' : 'Tidak Aktif',
                      icon: suaraNotifikasiAktif
                          ? Icons.volume_up
                          : Icons.volume_off,
                      value: suaraNotifikasiAktif,
                      onChanged: (nilai) {
                        suaraNotifikasiAktif = nilai;
                      },
                    ),

                    const Divider(),

                    // TAMPILAN NOTIFIKASI
                    switchTile(
                      title: 'Tampilan Notifikasi',
                      subtitle: modeGelap ? 'Mode Gelap' : 'Mode Terang',
                      icon: modeGelap ? Icons.dark_mode : Icons.light_mode,
                      value: modeGelap,
                      onChanged: (nilai) {
                        modeGelap = nilai;
                      },
                    ),
                  ],
                ),
              ),
            ),

            const SizedBox(height: 25),

            // TOMBOL SIMPAN
            SizedBox(
              width: double.infinity,
              height: 50,
              child: ElevatedButton.icon(
                onPressed: () {
                  String hasilFasilitas = fasilitas.entries
                      .where((item) => item.value)
                      .map((item) => item.key)
                      .join(', ');

                  String hasilFavorit = topikFavorit.join(', ');

                  showDialog(
                    context: context,
                    builder: (context) {
                      return AlertDialog(
                        title: const Text(
                          'Hasil Pilihan',
                          style: TextStyle(
                            fontWeight: FontWeight.bold,
                            color: Colors.blue,
                          ),
                        ),
                        content: SingleChildScrollView(
                          child: Column(
                            mainAxisSize: MainAxisSize.min,
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Text(
                                'Fasilitas Belajar:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                hasilFasilitas.isEmpty
                                    ? 'Belum ada pilihan'
                                    : hasilFasilitas,
                              ),

                              if (fasilitas['Video Pembelajaran'] == true) ...[
                                const SizedBox(height: 15),

                                const Text(
                                  'Volume Video:',
                                  style: TextStyle(
                                    fontWeight: FontWeight.bold,
                                  ),
                                ),
                                Text('${volumeVideo.round()}%'),

                                const SizedBox(height: 15),

                                const Text(
                                  'Waktu Belajar:',
                                  style: TextStyle(
                                    fontWeight: FontWeight.bold,
                                  ),
                                ),
                                Text(
                                  '${formatJam(waktuBelajar.start)} - '
                                  '${formatJam(waktuBelajar.end)} '
                                  '(${(waktuBelajar.end - waktuBelajar.start).round()} jam)',
                                ),
                              ],

                              const SizedBox(height: 15),

                              const Text(
                                'Metode Pembelajaran:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                metodePembelajaran ?? 'Belum dipilih',
                              ),

                              const SizedBox(height: 15),

                              const Text(
                                'Topik Pembelajaran:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                topikPembelajaran ?? 'Belum dipilih',
                              ),

                              const SizedBox(height: 15),

                              const Text(
                                'Topik Pembelajaran Favorit:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                hasilFavorit.isEmpty
                                    ? 'Belum ada pilihan'
                                    : hasilFavorit,
                              ),

                              const SizedBox(height: 15),

                              const Text(
                                'Kategori Materi:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                kategoriMateri ?? 'Belum dipilih',
                              ),

                              const SizedBox(height: 15),

                              const Text(
                                'Tindakan Terakhir:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                tindakanTerakhir ?? 'Belum ada tindakan',
                              ),

                              const SizedBox(height: 15),

                              const Text(
                                'Notifikasi:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                notifikasiAktif ? 'Aktif' : 'Tidak Aktif',
                              ),

                              const SizedBox(height: 15),

                              const Text(
                                'Suara Notifikasi:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                suaraNotifikasiAktif ? 'Aktif' : 'Tidak Aktif',
                              ),

                              const SizedBox(height: 15),

                              const Text(
                                'Tampilan Notifikasi:',
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              Text(
                                modeGelap ? 'Mode Gelap' : 'Mode Terang',
                              ),
                            ],
                          ),
                        ),
                        actions: [
                          TextButton(
                            onPressed: () {
                              Navigator.pop(context);
                            },
                            child: const Text('Tutup'),
                          ),
                        ],
                      );
                    },
                  );
                },
                icon: const Icon(
                  Icons.save,
                  color: Colors.white,
                ),
                label: const Text(
                  'Simpan Pilihan',
                  style: TextStyle(
                    color: Colors.white,
                    fontSize: 16,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                style: ElevatedButton.styleFrom(
                  backgroundColor: Colors.blue,
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
              ),
            ),

            const SizedBox(height: 20),
          ],
        ),
      ),
    );
  }

  // WIDGET CHECKBOXLISTTILE
  Widget fasilitasTile({
    required String title,
    required String subtitle,
    required IconData icon,
  }) {
    bool isSelected = fasilitas[title] ?? false;

    return AnimatedContainer(
      duration: const Duration(milliseconds: 250),
      decoration: BoxDecoration(
        color: isSelected ? Colors.blue.withOpacity(0.12) : Colors.transparent,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(
          color: isSelected ? Colors.blue : Colors.transparent,
          width: 1.5,
        ),
      ),
      child: CheckboxListTile(
        contentPadding: const EdgeInsets.symmetric(
          horizontal: 8,
          vertical: 4,
        ),
        title: Text(
          title,
          style: TextStyle(
            fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
            color: isSelected ? Colors.blue : Colors.black87,
          ),
        ),
        subtitle: Text(subtitle),
        secondary: Icon(
          icon,
          size: 30,
          color: isSelected ? Colors.blue : Colors.grey,
        ),
        value: isSelected,
        activeColor: Colors.blue,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
        ),
        onChanged: (value) {
          setState(() {
            fasilitas[title] = value ?? false;

            // Reset tindakan jika Modul PDF dinonaktifkan
            if (title == 'Modul PDF' && value != true) {
              tindakanTerakhir = null;
            }
          });
        },
      ),
    );
  }

  // WIDGET RADIOLISTTILE
  Widget metodeTile({
    required String title,
    required String subtitle,
    required IconData icon,
  }) {
    bool isSelected = metodePembelajaran == title;

    return AnimatedContainer(
      duration: const Duration(milliseconds: 250),
      decoration: BoxDecoration(
        color: isSelected ? Colors.blue.withOpacity(0.12) : Colors.transparent,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(
          color: isSelected ? Colors.blue : Colors.transparent,
          width: 1.5,
        ),
      ),
      child: RadioListTile<String>(
        contentPadding: const EdgeInsets.symmetric(
          horizontal: 8,
          vertical: 4,
        ),
        title: Text(
          title,
          style: TextStyle(
            fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
            color: isSelected ? Colors.blue : Colors.black87,
          ),
        ),
        subtitle: Text(subtitle),
        secondary: Icon(
          icon,
          size: 30,
          color: isSelected ? Colors.blue : Colors.grey,
        ),
        value: title,
        groupValue: metodePembelajaran,
        activeColor: Colors.blue,
        onChanged: (value) {
          setState(() {
            metodePembelajaran = value;
          });
        },
      ),
    );
  }
}
```