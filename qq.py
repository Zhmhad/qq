```dart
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

  // Tujuan Favorit (CheckBox)
  final Map<String, bool> tujuan = {
    'Bali': false,
    'Yogyakarta': false,
    'Bandung': false,
    'Labuan Bajo': false,
  };

  // Jenis Perjalanan (CheckBox)
  final Map<String, bool> jenis = {
    'Liburan': false,
    'Bisnis': false,
    'Studi': false,
    'Keluarga': false,
  };

  // Fasilitas yang Diinginkan (RadioButton)
  final List<String> fasilitasList = ['Hotel', 'Pesawat', 'Kereta', 'Sewa Mobil'];
  String? fasilitas;

  // Budget (Dropdown)
  final List<String> budgetList = [
    'Rp1.000.000 – Rp5.000.000',
    'Rp5.000.000 – Rp10.000.000',
    'Rp10.000.000 – Rp20.000.000',
    'Di atas Rp20.000.000',
  ];
  String budget = 'Rp1.000.000 – Rp5.000.000';

  // Durasi (Slider)
  double durasi = 3;

  // Switch
  bool notifPromo = true;
  bool suaraNotif = false;

  // Mode Tampilan (Dropdown)
  final List<String> modeList = ['Terang', 'Gelap', 'Sistem'];
  String mode = 'Terang';

  Widget card({required Widget child}) {
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.06),
            blurRadius: 8,
            offset: const Offset(0, 3),
          ),
        ],
      ),
      child: child,
    );
  }

  Widget iconBubble(IconData icon) {
    return Container(
      width: 44,
      height: 44,
      decoration: const BoxDecoration(
        color: Color(0xFFE3EEFB),
        shape: BoxShape.circle,
      ),
      child: Icon(icon, color: primary),
    );
  }

  Widget title(String text) => Text(
        text,
        style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
      );

  Widget checkGroup(Map<String, bool> data) {
    return Wrap(
      spacing: 4,
      children: data.keys.map((key) {
        return Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Checkbox(
              value: data[key],
              visualDensity: VisualDensity.compact,
              onChanged: (v) => setState(() => data[key] = v ?? false),
            ),
            Text(key, style: const TextStyle(fontSize: 13)),
          ],
        );
      }).toList(),
    );
  }

  Widget dropdown(
    String value,
    List<String> items,
    ValueChanged<String?> onChanged,
  ) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12),
      decoration: BoxDecoration(
        border: Border.all(color: Colors.grey.shade400),
        borderRadius: BorderRadius.circular(8),
      ),
      child: DropdownButtonHideUnderline(
        child: DropdownButton<String>(
          value: value,
          isExpanded: true,
          style: const TextStyle(fontSize: 13, color: Colors.black87),
          items: items
              .map((e) => DropdownMenuItem(value: e, child: Text(e)))
              .toList(),
          onChanged: onChanged,
        ),
      ),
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
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        iconBubble(Icons.location_on),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              title('Tujuan Favorit'),
                              checkGroup(tujuan),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Jenis Perjalanan
                  card(
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        iconBubble(Icons.work),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              title('Jenis Perjalanan'),
                              checkGroup(jenis),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Fasilitas yang Diinginkan
                  card(
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        iconBubble(Icons.hotel),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              title('Fasilitas yang Diinginkan'),
                              Wrap(
                                spacing: 4,
                                children: fasilitasList.map((f) {
                                  return Row(
                                    mainAxisSize: MainAxisSize.min,
                                    children: [
                                      Radio<String>(
                                        value: f,
                                        groupValue: fasilitas,
                                        visualDensity: VisualDensity.compact,
                                        onChanged: (v) =>
                                            setState(() => fasilitas = v),
                                      ),
                                      Text(f,
                                          style:
                                              const TextStyle(fontSize: 13)),
                                    ],
                                  );
                                }).toList(),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Budget Perjalanan
                  card(
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        iconBubble(Icons.account_balance_wallet),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              title('Budget Perjalanan'),
                              const SizedBox(height: 6),
                              dropdown(budget, budgetList,
                                  (v) => setState(() => budget = v!)),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Durasi Perjalanan
                  card(
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        iconBubble(Icons.calendar_month),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              title('Durasi Perjalanan (hari)'),
                              Row(
                                children: [
                                  Expanded(
                                    child: Slider(
                                      value: durasi,
                                      min: 1,
                                      max: 14,
                                      divisions: 13,
                                      onChanged: (v) =>
                                          setState(() => durasi = v),
                                    ),
                                  ),
                                  Text('${durasi.round()} hari',
                                      style: const TextStyle(
                                          fontWeight: FontWeight.w500)),
                                ],
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Notifikasi
                  card(
                    child: Column(
                      children: [
                        Row(
                          children: [
                            const Icon(Icons.notifications_none,
                                color: primary),
                            const SizedBox(width: 16),
                            const Expanded(child: Text('Notifikasi Promo')),
                            Switch(
                              value: notifPromo,
                              onChanged: (v) =>
                                  setState(() => notifPromo = v),
                            ),
                          ],
                        ),
                        Row(
                          children: [
                            const Icon(Icons.volume_up, color: primary),
                            const SizedBox(width: 16),
                            const Expanded(child: Text('Suara Notifikasi')),
                            Switch(
                              value: suaraNotif,
                              onChanged: (v) =>
                                  setState(() => suaraNotif = v),
                            ),
                          ],
                        ),
                      ],
                    ),
                  ),

                  // Mode Tampilan
                  card(
                    child: Row(
                      children: [
                        const Icon(Icons.palette, color: primary),
                        const SizedBox(width: 16),
                        const Expanded(
                          flex: 2,
                          child: Text('Mode Tampilan'),
                        ),
                        Expanded(
                          flex: 3,
                          child: dropdown(mode, modeList,
                              (v) => setState(() => mode = v!)),
                        ),
                      ],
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
```