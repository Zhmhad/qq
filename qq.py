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

  // Topik pembelajaran (ChoiceChip - pilih satu)
  String? topikPembelajaran;

  // Topik pembelajaran favorit (FilterChip - pilih banyak)
  final Set<String> topikFavorit = {};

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

                    // VIDEO PEMBELAJARAN
                    fasilitasTile(
                      title: 'Video Pembelajaran',
                      subtitle: 'Akses video materi pembelajaran.',
                      icon: Icons.play_circle_fill,
                    ),

                    const Divider(),

                    // MODUL PDF
                    fasilitasTile(
                      title: 'Modul PDF',
                      subtitle: 'Materi pembelajaran dalam bentuk PDF.',
                      icon: Icons.picture_as_pdf,
                    ),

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
                        content: Column(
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
                          ],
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
