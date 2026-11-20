import 'package:flutter/material.dart';

// =====================================================
// MAIN
// (Jika sudah punya main() sendiri, cukup pakai
//  theme: AppTheme.theme pada MaterialApp kamu)
// =====================================================

void main() => runApp(const MyShopApp());

class MyShopApp extends StatelessWidget {
  const MyShopApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'My Shop',
      theme: AppTheme.theme,
      home: const NavigationExample(),
    );
  }
}

// =====================================================
// THEME & STYLE
// =====================================================

class AppColors {
  static const Color primary = Color(0xFF6C4DFF);
  static const Color primarySoft = Color(0xFFEAE5FF);
  static const Color secondary = Color(0xFFFF7A45);
  static const Color background = Color(0xFFF6F5FB);
  static const Color success = Color(0xFF2EB67D);
  static const Color danger = Color(0xFFE5484D);
  static const Color textDark = Color(0xFF1F1B3A);
  static const Color textGrey = Color(0xFF7A7794);

  static const LinearGradient mainGradient = LinearGradient(
    colors: [Color(0xFF6C4DFF), Color(0xFF9B6BFF)],
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
  );

  static const LinearGradient warmGradient = LinearGradient(
    colors: [Color(0xFFFF7A45), Color(0xFFFF4D6D)],
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
  );
}

class AppTheme {
  static ThemeData get theme {
    return ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.fromSeed(
        seedColor: AppColors.primary,
        primary: AppColors.primary,
        secondary: AppColors.secondary,
      ),
      scaffoldBackgroundColor: AppColors.background,
      appBarTheme: const AppBarTheme(
        backgroundColor: AppColors.primary,
        foregroundColor: Colors.white,
        elevation: 0,
        centerTitle: true,
        titleTextStyle: TextStyle(
          fontSize: 20,
          fontWeight: FontWeight.bold,
          color: Colors.white,
        ),
      ),
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          backgroundColor: AppColors.primary,
          foregroundColor: Colors.white,
          elevation: 0,
          minimumSize: const Size(0, 50),
          padding: const EdgeInsets.symmetric(horizontal: 24),
          textStyle: const TextStyle(
            fontSize: 15,
            fontWeight: FontWeight.w600,
          ),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(14),
          ),
        ),
      ),
      navigationBarTheme: const NavigationBarThemeData(
        backgroundColor: Colors.white,
        surfaceTintColor: Colors.transparent,
        indicatorColor: AppColors.primarySoft,
        elevation: 8,
        height: 68,
      ),
      drawerTheme: const DrawerThemeData(
        backgroundColor: Colors.white,
        surfaceTintColor: Colors.transparent,
      ),
    );
  }
}

// ---------- Widget bantu (reusable) ----------

class AppCard extends StatelessWidget {
  final Widget child;
  final EdgeInsetsGeometry padding;
  final EdgeInsetsGeometry margin;
  final VoidCallback? onTap;
  final Border? border;

  const AppCard({
    super.key,
    required this.child,
    this.padding = const EdgeInsets.all(16),
    this.margin = const EdgeInsets.only(bottom: 12),
    this.onTap,
    this.border,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: margin,
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(18),
        border: border,
        boxShadow: const [
          BoxShadow(
            color: Color(0x146C4DFF),
            blurRadius: 14,
            offset: Offset(0, 6),
          ),
        ],
      ),
      child: Material(
        color: Colors.transparent,
        borderRadius: BorderRadius.circular(18),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: onTap,
          child: Padding(
            padding: padding,
            child: child,
          ),
        ),
      ),
    );
  }
}

class IconBadge extends StatelessWidget {
  final IconData icon;
  final Color color;
  final double size;

  const IconBadge({
    super.key,
    required this.icon,
    this.color = AppColors.primary,
    this.size = 48,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        color: color.withAlpha(35),
        borderRadius: BorderRadius.circular(14),
      ),
      child: Icon(icon, color: color, size: size * 0.5),
    );
  }
}

class SectionTitle extends StatelessWidget {
  final String text;

  const SectionTitle(this.text, {super.key});

  @override
  Widget build(BuildContext context) {
    return Text(
      text,
      style: const TextStyle(
        fontSize: 18,
        fontWeight: FontWeight.bold,
        color: AppColors.textDark,
      ),
    );
  }
}

class MenuCard extends StatelessWidget {
  final IconData icon;
  final Color color;
  final String title;
  final String subtitle;
  final VoidCallback? onTap;

  const MenuCard({
    super.key,
    required this.icon,
    required this.title,
    required this.subtitle,
    this.color = AppColors.primary,
    this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return AppCard(
      onTap: onTap,
      child: Row(
        children: [
          IconBadge(icon: icon, color: color),
          const SizedBox(width: 16),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  title,
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.bold,
                    color: AppColors.textDark,
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  subtitle,
                  style: const TextStyle(color: AppColors.textGrey),
                ),
              ],
            ),
          ),
          const Icon(
            Icons.arrow_forward_ios,
            size: 16,
            color: AppColors.textGrey,
          ),
        ],
      ),
    );
  }
}

class FadeSlideIn extends StatelessWidget {
  final Widget child;
  final int index;

  const FadeSlideIn({super.key, required this.child, this.index = 0});

  @override
  Widget build(BuildContext context) {
    return TweenAnimationBuilder<double>(
      tween: Tween(begin: 0.0, end: 1.0),
      duration: Duration(milliseconds: 400 + index * 100),
      curve: Curves.easeOut,
      builder: (context, value, child) {
        return Opacity(
          opacity: value,
          child: Transform.translate(
            offset: Offset(0, 24 * (1 - value)),
            child: child,
          ),
        );
      },
      child: child,
    );
  }
}

class _StatusChip extends StatelessWidget {
  final String label;
  final Color color;

  const _StatusChip({required this.label, required this.color});

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
      decoration: BoxDecoration(
        color: color.withAlpha(30),
        borderRadius: BorderRadius.circular(20),
      ),
      child: Text(
        label,
        style: TextStyle(
          color: color,
          fontSize: 12,
          fontWeight: FontWeight.bold,
        ),
      ),
    );
  }
}

class _PlaceholderView extends StatelessWidget {
  final IconData icon;
  final String title;
  final String subtitle;

  const _PlaceholderView({
    required this.icon,
    required this.title,
    required this.subtitle,
  });

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Container(
              width: 110,
              height: 110,
              decoration: const BoxDecoration(
                shape: BoxShape.circle,
                color: AppColors.primarySoft,
              ),
              child: Icon(icon, size: 52, color: AppColors.primary),
            ),
            const SizedBox(height: 20),
            Text(
              title,
              style: const TextStyle(
                fontSize: 22,
                fontWeight: FontWeight.bold,
                color: AppColors.textDark,
              ),
            ),
            const SizedBox(height: 8),
            Text(
              subtitle,
              textAlign: TextAlign.center,
              style: const TextStyle(color: AppColors.textGrey),
            ),
          ],
        ),
      ),
    );
  }
}

// =====================================================
// NAVIGATION (BOTTOM NAV + DRAWER)
// =====================================================

class NavigationExample extends StatefulWidget {
  const NavigationExample({super.key});

  @override
  State<NavigationExample> createState() => _NavigationExampleState();
}

class _NavigationExampleState extends State<NavigationExample> {
  // 0 = Home, 1 = Promo, 2 = Profile
  int selectedIndex = 0;

  final pages = const [
    HomePage(),
    PromoPage(),
    ProfilePage(),
  ];

  void logout() {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        backgroundColor: Colors.white,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(20),
        ),
        icon: const Icon(Icons.logout, color: AppColors.danger, size: 32),
        title: const Text(
          'Log Out',
          style: TextStyle(fontWeight: FontWeight.bold),
        ),
        content: const Text(
          'Apakah kamu yakin ingin keluar dari akun?',
          textAlign: TextAlign.center,
        ),
        actionsAlignment: MainAxisAlignment.center,
        actions: [
          TextButton(
            onPressed: () {
              Navigator.pop(context);
            },
            child: const Text(
              'Batal',
              style: TextStyle(color: AppColors.textGrey),
            ),
          ),
          ElevatedButton(
            style: ElevatedButton.styleFrom(
              backgroundColor: AppColors.danger,
              minimumSize: const Size(90, 44),
            ),
            onPressed: () {
              Navigator.pop(context);

              Navigator.pushAndRemoveUntil(
                context,
                MaterialPageRoute(
                  builder: (context) => const LoginPage(),
                ),
                (route) => false,
              );
            },
            child: const Text('Log Out'),
          ),
        ],
      ),
    );
  }

  // Tutup drawer lalu buka halaman baru
  void openPage(Widget page) {
    Navigator.pop(context);
    Navigator.push(
      context,
      MaterialPageRoute(builder: (context) => page),
    );
  }

  // Tutup drawer lalu pindah tab bottom navigation
  void selectTab(int index) {
    Navigator.pop(context);
    setState(() {
      selectedIndex = index;
    });
  }

  Widget drawerItem({
    required IconData icon,
    required String title,
    required VoidCallback onTap,
    Color? color,
    bool selected = false,
  }) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 2),
      child: ListTile(
        leading: Icon(icon, color: color ?? AppColors.primary),
        title: Text(
          title,
          style: TextStyle(
            fontWeight: FontWeight.w600,
            color: color ?? AppColors.textDark,
          ),
        ),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(14),
        ),
        selected: selected,
        selectedTileColor: AppColors.primarySoft,
        onTap: onTap,
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('My Shop'),
        actions: [
          IconButton(
            icon: const Badge(
              smallSize: 8,
              child: Icon(Icons.notifications_outlined),
            ),
            onPressed: () {},
          ),
          const SizedBox(width: 4),
        ],
      ),

      drawer: Drawer(
        child: ListView(
          padding: EdgeInsets.zero,
          children: [
            Container(
              width: double.infinity,
              padding: EdgeInsets.fromLTRB(
                20,
                MediaQuery.of(context).padding.top + 24,
                20,
                24,
              ),
              decoration: const BoxDecoration(
                gradient: AppColors.mainGradient,
                borderRadius: BorderRadius.only(
                  bottomRight: Radius.circular(32),
                ),
              ),
              child: const Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  CircleAvatar(
                    radius: 32,
                    backgroundColor: Colors.white,
                    child: Icon(
                      Icons.person,
                      size: 36,
                      color: AppColors.primary,
                    ),
                  ),
                  SizedBox(height: 14),
                  Text(
                    'Sunaryo',
                    style: TextStyle(
                      color: Colors.white,
                      fontSize: 20,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  SizedBox(height: 2),
                  Text(
                    'Selamat berbelanja!',
                    style: TextStyle(color: Colors.white70),
                  ),
                ],
              ),
            ),

            const SizedBox(height: 8),

            // ================= BAGIAN 1 =================
            drawerItem(
              icon: Icons.home,
              title: 'Home',
              selected: selectedIndex == 0,
              onTap: () => selectTab(0),
            ),
            drawerItem(
              icon: Icons.shopping_cart,
              title: 'My Cart',
              onTap: () => openPage(const ProductsPage()),
            ),
            drawerItem(
              icon: Icons.receipt_long,
              title: 'Orders',
              onTap: () => openPage(const OrdersPage()),
            ),
            drawerItem(
              icon: Icons.local_shipping_outlined,
              title: 'Delivery',
              onTap: () => openPage(const DeliveryPage()),
            ),

            const Divider(indent: 20, endIndent: 20),

            // ================= BAGIAN 2 =================
            drawerItem(
              icon: Icons.settings,
              title: 'Settings',
              onTap: () => openPage(const SettingsPage()),
            ),
            drawerItem(
              icon: Icons.help_outline,
              title: 'Help',
              onTap: () => openPage(const HelpPage()),
            ),
            drawerItem(
              icon: Icons.info_outline,
              title: 'About',
              onTap: () => openPage(const AboutPage()),
            ),
            drawerItem(
              icon: Icons.quiz_outlined,
              title: 'FAQ',
              onTap: () => openPage(const FaqPage()),
            ),

            const Divider(indent: 20, endIndent: 20),

            // ================= BAGIAN 3 =================
            drawerItem(
              icon: Icons.person,
              title: 'Profile',
              selected: selectedIndex == 2,
              onTap: () => selectTab(2),
            ),
            drawerItem(
              icon: Icons.logout,
              title: 'Log Out',
              color: AppColors.danger,
              onTap: () {
                Navigator.pop(context);
                logout();
              },
            ),

            const SizedBox(height: 16),
          ],
        ),
      ),

      body: AnimatedSwitcher(
        duration: const Duration(milliseconds: 300),
        child: KeyedSubtree(
          key: ValueKey(selectedIndex),
          child: pages[selectedIndex],
        ),
      ),

      bottomNavigationBar: NavigationBar(
        selectedIndex: selectedIndex,
        onDestinationSelected: (index) {
          setState(() {
            selectedIndex = index;
          });
        },
        destinations: const [
          NavigationDestination(
            icon: Icon(Icons.home_outlined),
            selectedIcon: Icon(Icons.home, color: AppColors.primary),
            label: 'Home',
          ),
          NavigationDestination(
            icon: Badge(
              label: Text('6'),
              child: Icon(Icons.local_offer_outlined),
            ),
            selectedIcon: Badge(
              label: Text('6'),
              child: Icon(Icons.local_offer, color: AppColors.primary),
            ),
            label: 'Promo',
          ),
          NavigationDestination(
            icon: Icon(Icons.person_outline),
            selectedIcon: Icon(Icons.person, color: AppColors.primary),
            label: 'Profile',
          ),
        ],
      ),
    );
  }
}

// =====================================================
// LOGIN
// =====================================================

class LoginPage extends StatelessWidget {
  const LoginPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Login'),
      ),
      body: Container(
        width: double.infinity,
        height: double.infinity,
        decoration: const BoxDecoration(gradient: AppColors.mainGradient),
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(24),
            child: AppCard(
              margin: EdgeInsets.zero,
              padding: const EdgeInsets.all(28),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Container(
                    width: 110,
                    height: 110,
                    decoration: const BoxDecoration(
                      shape: BoxShape.circle,
                      color: AppColors.primarySoft,
                    ),
                    child: const Icon(
                      Icons.person_outline,
                      size: 60,
                      color: AppColors.primary,
                    ),
                  ),

                  const SizedBox(height: 20),

                  const Text(
                    'Anda telah berhasil Log Out',
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.w600,
                      color: AppColors.textDark,
                    ),
                  ),

                  const SizedBox(height: 24),

                  SizedBox(
                    width: double.infinity,
                    child: ElevatedButton(
                      onPressed: () {
                        Navigator.pushReplacement(
                          context,
                          MaterialPageRoute(
                            builder: (context) => const NavigationExample(),
                          ),
                        );
                      },
                      child: const Text('Login Kembali'),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

// =====================================================
// HOME
// =====================================================

class HomePage extends StatelessWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Container(
          padding: const EdgeInsets.all(20),
          decoration: BoxDecoration(
            gradient: AppColors.mainGradient,
            borderRadius: BorderRadius.circular(24),
          ),
          child: Row(
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Welcome Back',
                      style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                            color: Colors.white,
                            fontWeight: FontWeight.bold,
                          ),
                    ),
                    const SizedBox(height: 8),
                    const Text(
                      'Temukan produk terbaik dengan harga spesial hari ini.',
                      style: TextStyle(color: Colors.white70),
                    ),
                  ],
                ),
              ),
              const SizedBox(width: 12),
              const Icon(
                Icons.shopping_bag_outlined,
                size: 64,
                color: Colors.white38,
              ),
            ],
          ),
        ),

        const SizedBox(height: 20),

        TextField(
          decoration: InputDecoration(
            hintText: 'Cari produk...',
            prefixIcon: const Icon(Icons.search, color: AppColors.primary),
            filled: true,
            fillColor: Colors.white,
            contentPadding: const EdgeInsets.symmetric(vertical: 16),
            border: OutlineInputBorder(
              borderRadius: BorderRadius.circular(16),
              borderSide: BorderSide.none,
            ),
          ),
        ),

        const SizedBox(height: 24),

        const SectionTitle('Menu Cepat'),

        const SizedBox(height: 12),

        MenuCard(
          icon: Icons.shopping_bag,
          color: AppColors.primary,
          title: 'Produk Pilihan',
          subtitle: 'Temukan produk terbaik',
          onTap: () {
            Navigator.push(
              context,
              MaterialPageRoute(
                builder: (context) => const ProductsPage(),
              ),
            );
          },
        ),

        MenuCard(
          icon: Icons.receipt_long,
          color: AppColors.secondary,
          title: 'Pesanan Saya',
          subtitle: 'Lihat status pesanan',
          onTap: () {
            Navigator.push(
              context,
              MaterialPageRoute(
                builder: (context) => const OrdersPage(),
              ),
            );
          },
        ),
      ],
    );
  }
}

// =====================================================
// PROMO (BOTTOM NAVIGATION)
// =====================================================

class PromoItem {
  final String name;
  final IconData icon;
  final Color color;
  final int originalPrice;
  final int discountPercent;

  const PromoItem({
    required this.name,
    required this.icon,
    required this.color,
    required this.originalPrice,
    required this.discountPercent,
  });

  int get saving => originalPrice * discountPercent ~/ 100;

  int get finalPrice => originalPrice - saving;
}

String formatRupiah(int value) {
  final text = value.toString();
  final buffer = StringBuffer();
  for (int i = 0; i < text.length; i++) {
    if (i > 0 && (text.length - i) % 3 == 0) buffer.write('.');
    buffer.write(text[i]);
  }
  return 'Rp$buffer';
}

class PromoPage extends StatelessWidget {
  const PromoPage({super.key});

  static const List<PromoItem> items = [
    PromoItem(
      name: 'Smartphone',
      icon: Icons.phone_android,
      color: Colors.deepPurple,
      originalPrice: 5000000,
      discountPercent: 20,
    ),
    PromoItem(
      name: 'Laptop',
      icon: Icons.laptop,
      color: Colors.blue,
      originalPrice: 10000000,
      discountPercent: 15,
    ),
    PromoItem(
      name: 'Headphone',
      icon: Icons.headphones,
      color: Colors.pink,
      originalPrice: 750000,
      discountPercent: 30,
    ),
    PromoItem(
      name: 'Smartwatch',
      icon: Icons.watch,
      color: Colors.teal,
      originalPrice: 1500000,
      discountPercent: 25,
    ),
    PromoItem(
      name: 'Kamera',
      icon: Icons.camera_alt,
      color: Colors.orange,
      originalPrice: 6500000,
      discountPercent: 10,
    ),
    PromoItem(
      name: 'Speaker Bluetooth',
      icon: Icons.speaker,
      color: Colors.green,
      originalPrice: 500000,
      discountPercent: 35,
    ),
  ];

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Container(
          padding: const EdgeInsets.all(20),
          decoration: BoxDecoration(
            gradient: AppColors.warmGradient,
            borderRadius: BorderRadius.circular(24),
          ),
          child: Row(
            children: [
              const Icon(Icons.bolt, color: Colors.white, size: 48),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Promo Spesial',
                      style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                            color: Colors.white,
                            fontWeight: FontWeight.bold,
                          ),
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'Diskon hingga 35% untuk barang pilihan',
                      style: TextStyle(color: Colors.white70),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),

        const SizedBox(height: 20),

        ...List.generate(
          items.length,
          (i) => FadeSlideIn(
            index: i,
            child: _PromoCard(item: items[i]),
          ),
        ),
      ],
    );
  }
}

class _PromoCard extends StatelessWidget {
  final PromoItem item;

  const _PromoCard({required this.item});

  @override
  Widget build(BuildContext context) {
    return AppCard(
      child: Row(
        children: [
          Container(
            width: 64,
            height: 64,
            decoration: BoxDecoration(
              color: item.color.withAlpha(35),
              borderRadius: BorderRadius.circular(18),
            ),
            child: Icon(item.icon, size: 32, color: item.color),
          ),
          const SizedBox(width: 16),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  item.name,
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.bold,
                    color: AppColors.textDark,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  formatRupiah(item.originalPrice),
                  style: const TextStyle(
                    decoration: TextDecoration.lineThrough,
                    color: AppColors.textGrey,
                    fontSize: 12,
                  ),
                ),
                Text(
                  formatRupiah(item.finalPrice),
                  style: const TextStyle(
                    fontSize: 17,
                    fontWeight: FontWeight.bold,
                    color: AppColors.danger,
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  'Hemat ${formatRupiah(item.saving)}',
                  style: const TextStyle(
                    fontSize: 12,
                    color: AppColors.success,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ),
          ),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
            decoration: BoxDecoration(
              gradient: AppColors.warmGradient,
              borderRadius: BorderRadius.circular(10),
            ),
            child: Text(
              '-${item.discountPercent}%',
              style: const TextStyle(
                color: Colors.white,
                fontWeight: FontWeight.bold,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

// =====================================================
// PRODUCTS / MY CART
// =====================================================

class ProductsPage extends StatelessWidget {
  const ProductsPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('My Cart'),
      ),
      body: ListView(
        padding: const EdgeInsets.all(20),
        children: [
          const FadeSlideIn(
            index: 0,
            child: _CartItem(
              icon: Icons.phone_android,
              name: 'Smartphone',
              price: 'Rp5.000.000',
              color: Colors.deepPurple,
            ),
          ),

          const FadeSlideIn(
            index: 1,
            child: _CartItem(
              icon: Icons.laptop,
              name: 'Laptop',
              price: 'Rp10.000.000',
              color: Colors.blue,
            ),
          ),

          const SizedBox(height: 20),

          ElevatedButton.icon(
            onPressed: () {
              Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (context) => const CheckoutPage(),
                ),
              );
            },
            icon: const Icon(Icons.shopping_cart_checkout),
            label: const Text('Checkout'),
          ),
        ],
      ),
    );
  }
}

class _CartItem extends StatelessWidget {
  final IconData icon;
  final String name;
  final String price;
  final Color color;

  const _CartItem({
    required this.icon,
    required this.name,
    required this.price,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return AppCard(
      child: Row(
        children: [
          IconBadge(icon: icon, color: color, size: 56),
          const SizedBox(width: 16),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  name,
                  style: const TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.bold,
                    color: AppColors.textDark,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  price,
                  style: const TextStyle(
                    color: AppColors.primary,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ),
          ),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
            decoration: BoxDecoration(
              color: AppColors.primarySoft,
              borderRadius: BorderRadius.circular(10),
            ),
            child: const Text(
              'x1',
              style: TextStyle(
                color: AppColors.primary,
                fontWeight: FontWeight.bold,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

// =====================================================
// CHECKOUT
// =====================================================

class CheckoutPage extends StatelessWidget {
  const CheckoutPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Checkout'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(24),
              decoration: BoxDecoration(
                gradient: AppColors.mainGradient,
                borderRadius: BorderRadius.circular(24),
              ),
              child: const Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    'Total Pembayaran',
                    style: TextStyle(fontSize: 16, color: Colors.white70),
                  ),
                  SizedBox(height: 8),
                  Text(
                    'Rp5.000.000',
                    style: TextStyle(
                      fontSize: 32,
                      fontWeight: FontWeight.bold,
                      color: Colors.white,
                    ),
                  ),
                ],
              ),
            ),

            const SizedBox(height: 16),

            const AppCard(
              child: Row(
                children: [
                  IconBadge(
                    icon: Icons.account_balance_wallet_outlined,
                    color: AppColors.secondary,
                    size: 44,
                  ),
                  SizedBox(width: 16),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'Metode Pembayaran',
                          style: TextStyle(
                            fontWeight: FontWeight.bold,
                            color: AppColors.textDark,
                          ),
                        ),
                        Text(
                          'Transfer Bank',
                          style: TextStyle(color: AppColors.textGrey),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),

            const Spacer(),

            SizedBox(
              width: double.infinity,
              child: ElevatedButton(
                onPressed: () {
                  Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (context) => const SuccessPage(),
                    ),
                  );
                },
                child: const Text('Bayar Sekarang'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

// =====================================================
// SUCCESS
// =====================================================

class SuccessPage extends StatelessWidget {
  const SuccessPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Sukses'),
      ),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TweenAnimationBuilder<double>(
                tween: Tween(begin: 0.0, end: 1.0),
                duration: const Duration(milliseconds: 700),
                curve: Curves.elasticOut,
                builder: (context, value, child) {
                  return Transform.scale(scale: value, child: child);
                },
                child: Container(
                  width: 140,
                  height: 140,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    color: AppColors.success.withAlpha(30),
                  ),
                  child: const Icon(
                    Icons.check_circle,
                    size: 96,
                    color: AppColors.success,
                  ),
                ),
              ),

              const SizedBox(height: 24),

              const Text(
                'Pembayaran Berhasil',
                style: TextStyle(
                  fontSize: 22,
                  fontWeight: FontWeight.bold,
                  color: AppColors.textDark,
                ),
              ),

              const SizedBox(height: 8),

              const Text(
                'Terima kasih sudah berbelanja di My Shop.',
                textAlign: TextAlign.center,
                style: TextStyle(color: AppColors.textGrey),
              ),

              const SizedBox(height: 24),

              ElevatedButton(
                onPressed: () {
                  Navigator.popUntil(
                    context,
                    (route) => route.isFirst,
                  );
                },
                child: const Text('Kembali ke Home'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

// =====================================================
// INDIKATOR ALUR LINEAR
// Pengiriman -> Pesanan Saya -> Lacak Pesanan
// =====================================================

class _FlowIndicator extends StatelessWidget {
  final int currentStep;

  const _FlowIndicator({required this.currentStep});

  static const List<String> labels = [
    'Pengiriman',
    'Pesanan Saya',
    'Lacak Pesanan',
  ];

  @override
  Widget build(BuildContext context) {
    return AppCard(
      margin: EdgeInsets.zero,
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: List.generate(labels.length * 2 - 1, (i) {
          if (i.isOdd) {
            final stepBefore = i ~/ 2;
            return Expanded(
              child: Padding(
                padding: const EdgeInsets.only(top: 13, left: 4, right: 4),
                child: Container(
                  height: 3,
                  decoration: BoxDecoration(
                    color: stepBefore < currentStep
                        ? AppColors.primary
                        : Colors.grey.shade300,
                    borderRadius: BorderRadius.circular(2),
                  ),
                ),
              ),
            );
          }

          final step = i ~/ 2;
          final done = step < currentStep;
          final active = step == currentStep;

          return Column(
            children: [
              CircleAvatar(
                radius: 14,
                backgroundColor: (done || active)
                    ? AppColors.primary
                    : Colors.grey.shade300,
                child: done
                    ? const Icon(Icons.check, size: 16, color: Colors.white)
                    : Text(
                        '${step + 1}',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.bold,
                          color: active ? Colors.white : Colors.black54,
                        ),
                      ),
              ),
              const SizedBox(height: 4),
              Text(
                labels[step],
                style: TextStyle(
                  fontSize: 11,
                  fontWeight: active ? FontWeight.bold : FontWeight.normal,
                  color: (done || active)
                      ? AppColors.primary
                      : AppColors.textGrey,
                ),
              ),
            ],
          );
        }),
      ),
    );
  }
}

// =====================================================
// DELIVERY  (LANGKAH 1 ALUR LINEAR)
// =====================================================

class DeliveryPage extends StatefulWidget {
  const DeliveryPage({super.key});

  @override
  State<DeliveryPage> createState() => _DeliveryPageState();
}

class _DeliveryPageState extends State<DeliveryPage> {
  int selectedOption = 0;

  final List<Map<String, dynamic>> options = const [
    {
      'icon': Icons.local_shipping,
      'title': 'Reguler',
      'desc': 'Estimasi 3-5 hari kerja',
      'price': 'Rp15.000',
    },
    {
      'icon': Icons.flash_on,
      'title': 'Express',
      'desc': 'Estimasi 1-2 hari kerja',
      'price': 'Rp30.000',
    },
    {
      'icon': Icons.two_wheeler,
      'title': 'Same Day',
      'desc': 'Tiba hari ini (area kota)',
      'price': 'Rp50.000',
    },
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Pengiriman'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const _FlowIndicator(currentStep: 0),

            const SizedBox(height: 24),

            const SectionTitle('Pilih Layanan Pengiriman'),

            const SizedBox(height: 12),

            ...List.generate(options.length, (index) {
              final option = options[index];
              final selected = selectedOption == index;

              return AppCard(
                border: Border.all(
                  color: selected ? AppColors.primary : Colors.transparent,
                  width: 2,
                ),
                onTap: () {
                  setState(() {
                    selectedOption = index;
                  });
                },
                child: Row(
                  children: [
                    IconBadge(
                      icon: option['icon'] as IconData,
                      color: selected ? AppColors.primary : AppColors.textGrey,
                    ),
                    const SizedBox(width: 16),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            option['title'] as String,
                            style: const TextStyle(
                              fontSize: 16,
                              fontWeight: FontWeight.bold,
                              color: AppColors.textDark,
                            ),
                          ),
                          const SizedBox(height: 2),
                          Text(
                            option['desc'] as String,
                            style: const TextStyle(
                              color: AppColors.textGrey,
                              fontSize: 13,
                            ),
                          ),
                        ],
                      ),
                    ),
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.end,
                      children: [
                        Text(
                          option['price'] as String,
                          style: const TextStyle(
                            fontWeight: FontWeight.bold,
                            color: AppColors.primary,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Icon(
                          selected
                              ? Icons.check_circle
                              : Icons.radio_button_unchecked,
                          size: 20,
                          color: selected
                              ? AppColors.primary
                              : AppColors.textGrey,
                        ),
                      ],
                    ),
                  ],
                ),
              );
            }),

            const Spacer(),

            SizedBox(
              width: double.infinity,
              child: ElevatedButton.icon(
                onPressed: () {
                  Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (context) => const OrdersPage(),
                    ),
                  );
                },
                icon: const Icon(Icons.arrow_forward),
                label: const Text('Lanjut ke Pesanan Saya'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

// =====================================================
// ORDERS / PESANAN SAYA  (LANGKAH 2 ALUR LINEAR)
// =====================================================

class OrdersPage extends StatelessWidget {
  const OrdersPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Orders'),
      ),
      body: ListView(
        padding: const EdgeInsets.all(20),
        children: [
          const _FlowIndicator(currentStep: 1),

          const SizedBox(height: 24),

          const SectionTitle('Pesanan Saya'),

          const SizedBox(height: 12),

          FadeSlideIn(
            index: 0,
            child: AppCard(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        'INV-2026-0001',
                        style: TextStyle(
                          fontWeight: FontWeight.bold,
                          color: AppColors.textDark,
                        ),
                      ),
                      _StatusChip(
                        label: 'Dalam Pengiriman',
                        color: AppColors.secondary,
                      ),
                    ],
                  ),
                  const Divider(height: 24),
                  const Row(
                    children: [
                      IconBadge(
                        icon: Icons.phone_android,
                        color: Colors.deepPurple,
                      ),
                      SizedBox(width: 16),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              'Smartphone',
                              style: TextStyle(
                                fontWeight: FontWeight.bold,
                                fontSize: 16,
                                color: AppColors.textDark,
                              ),
                            ),
                            Text(
                              '1 barang',
                              style: TextStyle(color: AppColors.textGrey),
                            ),
                          ],
                        ),
                      ),
                      Text(
                        'Rp5.000.000',
                        style: TextStyle(
                          fontWeight: FontWeight.bold,
                          color: AppColors.primary,
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 16),
                  SizedBox(
                    width: double.infinity,
                    child: ElevatedButton.icon(
                      onPressed: () {
                        Navigator.push(
                          context,
                          MaterialPageRoute(
                            builder: (context) => const TrackOrderPage(),
                          ),
                        );
                      },
                      icon: const Icon(Icons.location_searching),
                      label: const Text('Lacak Pesanan Saya'),
                    ),
                  ),
                ],
              ),
            ),
          ),

          const FadeSlideIn(
            index: 1,
            child: AppCard(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        'INV-2026-0000',
                        style: TextStyle(
                          fontWeight: FontWeight.bold,
                          color: AppColors.textDark,
                        ),
                      ),
                      _StatusChip(
                        label: 'Selesai',
                        color: AppColors.success,
                      ),
                    ],
                  ),
                  Divider(height: 24),
                  Row(
                    children: [
                      IconBadge(icon: Icons.laptop, color: Colors.blue),
                      SizedBox(width: 16),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              'Laptop',
                              style: TextStyle(
                                fontWeight: FontWeight.bold,
                                fontSize: 16,
                                color: AppColors.textDark,
                              ),
                            ),
                            Text(
                              '1 barang',
                              style: TextStyle(color: AppColors.textGrey),
                            ),
                          ],
                        ),
                      ),
                      Text(
                        'Rp10.000.000',
                        style: TextStyle(
                          fontWeight: FontWeight.bold,
                          color: AppColors.primary,
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}

// =====================================================
// TRACK ORDER / LACAK PESANAN  (LANGKAH 3 ALUR LINEAR)
// =====================================================

class TrackOrderPage extends StatelessWidget {
  const TrackOrderPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Lacak Pesanan'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const _FlowIndicator(currentStep: 2),

            const SizedBox(height: 24),

            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                gradient: AppColors.mainGradient,
                borderRadius: BorderRadius.circular(24),
              ),
              child: const Row(
                children: [
                  Icon(Icons.local_shipping, color: Colors.white, size: 44),
                  SizedBox(width: 16),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'No. Resi',
                          style: TextStyle(color: Colors.white70),
                        ),
                        Text(
                          'JNE1234567890',
                          style: TextStyle(
                            color: Colors.white,
                            fontSize: 20,
                            fontWeight: FontWeight.bold,
                          ),
                        ),
                        Text(
                          'Reguler • INV-2026-0001',
                          style: TextStyle(color: Colors.white70),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),

            const SizedBox(height: 20),

            const SectionTitle('Status Pengiriman'),

            const SizedBox(height: 12),

            AppCard(
              margin: EdgeInsets.zero,
              padding: const EdgeInsets.symmetric(vertical: 8),
              child: Stepper(
                physics: const NeverScrollableScrollPhysics(),
                currentStep: 2,
                controlsBuilder: (context, details) =>
                    const SizedBox.shrink(),
                steps: const [
                  Step(
                    title: Text('Pesanan Dibuat'),
                    content: Text('Pesanan kamu sudah kami terima.'),
                    isActive: true,
                    state: StepState.complete,
                  ),
                  Step(
                    title: Text('Dikemas'),
                    content: Text('Penjual sedang mengemas barang.'),
                    isActive: true,
                    state: StepState.complete,
                  ),
                  Step(
                    title: Text('Dalam Perjalanan'),
                    content: Text('Paket sedang menuju alamat tujuan.'),
                    isActive: true,
                  ),
                  Step(
                    title: Text('Tiba di Tujuan'),
                    content: Text('Paket telah sampai.'),
                    isActive: false,
                  ),
                ],
              ),
            ),

            const SizedBox(height: 20),

            SizedBox(
              width: double.infinity,
              child: ElevatedButton(
                onPressed: () {
                  Navigator.popUntil(
                    context,
                    (route) => route.isFirst,
                  );
                },
                child: const Text('Kembali ke Home'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

// =====================================================
// SETTINGS
// =====================================================

class SettingsPage extends StatelessWidget {
  const SettingsPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Settings'),
      ),
      body: const _PlaceholderView(
        icon: Icons.settings_outlined,
        title: 'Settings',
        subtitle: 'Atur preferensi aplikasi kamu di sini.',
      ),
    );
  }
}

// =====================================================
// HELP
// =====================================================

class HelpPage extends StatelessWidget {
  const HelpPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Help'),
      ),
      body: const _PlaceholderView(
        icon: Icons.support_agent,
        title: 'Help & Support',
        subtitle: 'Butuh bantuan? Tim kami siap membantu kamu.',
      ),
    );
  }
}

// =====================================================
// ABOUT
// =====================================================

class AboutPage extends StatelessWidget {
  const AboutPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('About'),
      ),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Container(
                width: 110,
                height: 110,
                decoration: const BoxDecoration(
                  shape: BoxShape.circle,
                  gradient: AppColors.mainGradient,
                ),
                child: const Icon(
                  Icons.storefront,
                  size: 56,
                  color: Colors.white,
                ),
              ),
              const SizedBox(height: 20),
              const Text(
                'My Shop',
                style: TextStyle(
                  fontSize: 26,
                  fontWeight: FontWeight.bold,
                  color: AppColors.textDark,
                ),
              ),
              const SizedBox(height: 6),
              const _StatusChip(
                label: 'Versi 1.0.0',
                color: AppColors.primary,
              ),
              const SizedBox(height: 20),
              const Text(
                'My Shop adalah aplikasi belanja online yang memudahkan kamu menemukan produk, mendapatkan promo, dan melacak pesanan.',
                textAlign: TextAlign.center,
                style: TextStyle(color: AppColors.textGrey, height: 1.5),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

// =====================================================
// FAQ
// =====================================================

class FaqPage extends StatelessWidget {
  const FaqPage({super.key});

  static const List<Map<String, String>> faqs = [
    {
      'q': 'Bagaimana cara melakukan pemesanan?',
      'a': 'Pilih produk, masukkan ke My Cart, lalu tekan Checkout dan lakukan pembayaran.',
    },
    {
      'q': 'Bagaimana cara melacak pesanan?',
      'a': 'Buka menu Delivery, lanjut ke Pesanan Saya, lalu tekan Lacak Pesanan Saya.',
    },
    {
      'q': 'Berapa lama estimasi pengiriman?',
      'a': 'Reguler 3-5 hari kerja, Express 1-2 hari kerja, dan Same Day tiba di hari yang sama.',
    },
    {
      'q': 'Di mana saya bisa melihat promo?',
      'a': 'Promo tersedia pada menu Promo di navigasi bawah aplikasi.',
    },
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('FAQ'),
      ),
      body: ListView.builder(
        padding: const EdgeInsets.all(20),
        itemCount: faqs.length,
        itemBuilder: (context, index) {
          final faq = faqs[index];
          return FadeSlideIn(
            index: index,
            child: AppCard(
              padding: EdgeInsets.zero,
              child: ExpansionTile(
                shape: const Border(),
                collapsedShape: const Border(),
                iconColor: AppColors.primary,
                collapsedIconColor: AppColors.textGrey,
                leading: const Icon(
                  Icons.help_outline,
                  color: AppColors.primary,
                ),
                title: Text(
                  faq['q']!,
                  style: const TextStyle(
                    fontWeight: FontWeight.w600,
                    color: AppColors.textDark,
                  ),
                ),
                childrenPadding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
                expandedCrossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    faq['a']!,
                    style: const TextStyle(
                      color: AppColors.textGrey,
                      height: 1.5,
                    ),
                  ),
                ],
              ),
            ),
          );
        },
      ),
    );
  }
}

// =====================================================
// PROFILE
// =====================================================

class ProfilePage extends StatelessWidget {
  const ProfilePage({super.key});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Container(
          width: double.infinity,
          padding: const EdgeInsets.all(24),
          decoration: BoxDecoration(
            gradient: AppColors.mainGradient,
            borderRadius: BorderRadius.circular(24),
          ),
          child: const Column(
            children: [
              CircleAvatar(
                radius: 44,
                backgroundColor: Colors.white,
                child: Icon(
                  Icons.person,
                  size: 48,
                  color: AppColors.primary,
                ),
              ),
              SizedBox(height: 12),
              Text(
                'Sunaryo',
                style: TextStyle(
                  color: Colors.white,
                  fontSize: 22,
                  fontWeight: FontWeight.bold,
                ),
              ),
              SizedBox(height: 2),
              Text(
                'Member My Shop',
                style: TextStyle(color: Colors.white70),
              ),
            ],
          ),
        ),

        const SizedBox(height: 20),

        MenuCard(
          icon: Icons.edit_outlined,
          color: AppColors.primary,
          title: 'Edit Profil',
          subtitle: 'Ubah data diri kamu',
          onTap: () {},
        ),
        MenuCard(
          icon: Icons.location_on_outlined,
          color: AppColors.secondary,
          title: 'Alamat Pengiriman',
          subtitle: 'Kelola alamat tujuan',
          onTap: () {},
        ),
        MenuCard(
          icon: Icons.account_balance_wallet_outlined,
          color: AppColors.success,
          title: 'Metode Pembayaran',
          subtitle: 'Atur cara pembayaran',
          onTap: () {},
        ),
      ],
    );
  }
}