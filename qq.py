import 'package:flutter/material.dart';

void main() => runApp(const MyApp());

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: const Color(0xFF1565C0),
        scaffoldBackgroundColor: const Color(0xFFEAF1FB),
      ),
      home: const PengaturanPerjalananPage(),
    );
  }
}

class PengaturanPerjalananPage extends StatefulWidget {
  const PengaturanPerjalananPage({super.key});

  @override
  State<PengaturanPerjalananPage> createState() =>
      _PengaturanPerjalananPageState();
}

class _PengaturanPerjalananPageState extends State<PengaturanPerjalananPage> {
  static const Color primary = Color(0xFF1565C0);

  // Tujuan Favorit: multiple selection (FilterChip)
  final List<String> tujuanList = ['Bali', 'Yogyakarta', 'Bandung', 'Labuan Bajo'];
  final Set<String> tujuan = {};

  // Jenis Perjalanan: single selection (ChoiceChip)
  final List<String> jenisList = ['Liburan', 'Bisnis', 'Studi', 'Keluarga'];
  String? jenis = 'Liburan';

  // Fasilitas: multiple selection (Checkbox), dipisah per kategori
  final List<String> akomodasiList = ['Hotel'];
  final List<String> transportasiList = ['Pesawat', 'Kereta', 'Sewa Mobil'];
  final Set<String> fasilitas = {};

  // Budget: RangeSlider
  RangeValues budget = const RangeValues(1000000, 5000000);

  // Durasi: Slider
  double durasi = 3;

  // Switch
  bool notifPromo = true;
  bool suaraNotif = false;

  // Mode Tampilan: SegmentedButton (single selection)
  String mode = 'Terang';

  String rupiah(double v) {
    final s = v.round().toString();
    final f = s.replaceAllMapped(
      RegExp(r'\B(?=(\d{3})+(?!\d))'),
      (m) => '.',
    );
    return 'Rp$f';
  }

  Widget card({
    required IconData icon,
    required String title,
    String? hint,
    required Widget child,
  }) {
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withAlpha(15),
            blurRadius: 8,
            offset: const Offset(0, 3),
          ),
        ],
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Container(
            width: 44,
            height: 44,
            decoration: const BoxDecoration(
              color: Color(0xFFE3EEFB),
              shape: BoxShape.circle,
            ),
            child: Icon(icon, color: primary),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  title,
                  style: const TextStyle(
                      fontWeight: FontWeight.bold, fontSize: 15),
                ),
                if (hint != null)
                  Padding(
                    padding: const EdgeInsets.only(top: 2),
                    child: Text(
                      hint,
                      style: TextStyle(
                          fontSize: 12, color: Colors.grey.shade600),
                    ),
                  ),
                const SizedBox(height: 8),
                child,
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget subLabel(String text) => Padding(
        padding: const EdgeInsets.only(top: 4, bottom: 2),
        child: Text(
          text,
          style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w600,
              color: Colors.grey.shade700),
        ),
      );

  Widget checkTile(String label) {
    return CheckboxListTile(
      value: fasilitas.contains(label),
      title: Text(label, style: const TextStyle(fontSize: 14)),
      controlAffinity: ListTileControlAffinity.leading,
      contentPadding: EdgeInsets.zero,
      dense: true,
      onChanged: (v) => setState(() {
        if (v == true) {
          fasilitas.add(label);
        } else {
          fasilitas.remove(label);
        }
      }),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: primary,
        foregroundColor: Colors.white,
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () {},
        ),
        title: const Text('Pengaturan Perjalanan',
            style: TextStyle(fontSize: 17)),
        actions: const [
          Icon(Icons.cloud, color: Colors.white54),
          SizedBox(width: 8),
          Icon(Icons.flight, size: 36),
          SizedBox(width: 16),
        ],
      ),
      body: SafeArea(
        child: Column(
          children: [
            Expanded(
              child: ListView(
                padding: const EdgeInsets.all(12),
                children: [
                  // Tujuan Favorit
                  card(
                    icon: Icons.location_on,
                    title: 'Tujuan Favorit',
                    hint: 'Boleh pilih lebih dari satu',
                    child: Wrap(
                      spacing: 8,
                      runSpacing: 8,
                      children: tujuanList.map((t) {
                        return FilterChip(
                          label: Text(t),
                          selected: tujuan.contains(t),
                          onSelected: (v) => setState(() {
                            if (v) {
                              tujuan.add(t);
                            } else {
                              tujuan.remove(t);
                            }
                          }),
                        );
                      }).toList(),
                    ),
                  ),

                  // Jenis Perjalanan
                  card(
                    icon: Icons.work,
                    title: 'Jenis Perjalanan',
                    hint: 'Pilih salah satu',
                    child: Wrap(
                      spacing: 8,
                      runSpacing: 8,
                      children: jenisList.map((j) {
                        return ChoiceChip(
                          label: Text(j),
                          selected: jenis == j,
                          onSelected: (v) {
                            if (v) setState(() => jenis = j);
                          },
                        );
                      }).toList(),
                    ),
                  ),

                  // Fasilitas yang Diinginkan
                  card(
                    icon: Icons.hotel,
                    title: 'Fasilitas yang Diinginkan',
                    hint: 'Boleh pilih lebih dari satu',
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        subLabel('Akomodasi'),
                        ...akomodasiList.map(checkTile),
                        subLabel('Transportasi'),
                        ...transportasiList.map(checkTile),
                      ],
                    ),
                  ),

                  // Budget Perjalanan
                  card(
                    icon: Icons.account_balance_wallet,
                    title: 'Budget Perjalanan',
                    hint: 'Geser kedua ujung untuk menentukan rentang',
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        RangeSlider(
                          values: budget,
                          min: 0,
                          max: 20000000,
                          divisions: 40,
                          labels: RangeLabels(
                            rupiah(budget.start),
                            rupiah(budget.end),
                          ),
                          onChanged: (v) => setState(() => budget = v),
                        ),
                        Padding(
                          padding:
                              const EdgeInsets.symmetric(horizontal: 12),
                          child: Row(
                            mainAxisAlignment:
                                MainAxisAlignment.spaceBetween,
                            children: [
                              Text(rupiah(budget.start),
                                  style: const TextStyle(
                                      fontWeight: FontWeight.w600)),
                              Text(rupiah(budget.end),
                                  style: const TextStyle(
                                      fontWeight: FontWeight.w600)),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Durasi Perjalanan
                  card(
                    icon: Icons.calendar_month,
                    title: 'Durasi Perjalanan (hari)',
                    hint: 'Pilih antara 1 sampai 14 hari',
                    child: Column(
                      children: [
                        Slider(
                          value: durasi,
                          min: 1,
                          max: 14,
                          divisions: 13,
                          label: '${durasi.round()} hari',
                          onChanged: (v) => setState(() => durasi = v),
                        ),
                        Padding(
                          padding:
                              const EdgeInsets.symmetric(horizontal: 12),
                          child: Row(
                            mainAxisAlignment:
                                MainAxisAlignment.spaceBetween,
                            children: [
                              Text('1 hari',
                                  style: TextStyle(
                                      color: Colors.grey.shade600,
                                      fontSize: 12)),
                              Text('${durasi.round()} hari',
                                  style: const TextStyle(
                                      fontWeight: FontWeight.w600)),
                              Text('14 hari',
                                  style: TextStyle(
                                      color: Colors.grey.shade600,
                                      fontSize: 12)),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Notifikasi
                  card(
                    icon: Icons.notifications_none,
                    title: 'Notifikasi',
                    hint: 'Suara aktif hanya jika notifikasi promo menyala',
                    child: Column(
                      children: [
                        SwitchListTile(
                          contentPadding: EdgeInsets.zero,
                          dense: true,
                          title: const Text('Notifikasi Promo'),
                          value: notifPromo,
                          onChanged: (v) => setState(() {
                            notifPromo = v;
                            if (!v) suaraNotif = false;
                          }),
                        ),
                        SwitchListTile(
                          contentPadding: EdgeInsets.zero,
                          dense: true,
                          title: const Text('Suara Notifikasi'),
                          value: suaraNotif,
                          onChanged: notifPromo
                              ? (v) => setState(() => suaraNotif = v)
                              : null,
                        ),
                      ],
                    ),
                  ),

                  // Mode Tampilan
                  card(
                    icon: Icons.palette,
                    title: 'Mode Tampilan',
                    hint: 'Pilih salah satu',
                    child: SizedBox(
                      width: double.infinity,
                      child: SegmentedButton<String>(
                        showSelectedIcon: false,
                        segments: const [
                          ButtonSegment(value: 'Terang', label: Text('Terang')),
                          ButtonSegment(value: 'Gelap', label: Text('Gelap')),
                          ButtonSegment(value: 'Sistem', label: Text('Sistem')),
                        ],
                        selected: {mode},
                        onSelectionChanged: (s) =>
                            setState(() => mode = s.first),
                      ),
                    ),
                  ),

                  Padding(
                    padding: const EdgeInsets.only(bottom: 4),
                    child: Text(
                      'Semua perubahan baru diterapkan setelah menekan Simpan Pengaturan.',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                          fontSize: 12, color: Colors.grey.shade700),
                    ),
                  ),
                ],
              ),
            ),

            // Tombol Simpan
            Padding(
              padding: const EdgeInsets.fromLTRB(24, 4, 24, 12),
              child: SizedBox(
                width: double.infinity,
                height: 50,
                child: ElevatedButton(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: primary,
                    foregroundColor: Colors.white,
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(25),
                    ),
                  ),
                  onPressed: () {
                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(
                          content: Text('Pengaturan berhasil disimpan')),
                    );
                  },
                  child: const Text('Simpan Pengaturan',
                      style: TextStyle(
                          fontSize: 16, fontWeight: FontWeight.w600)),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}