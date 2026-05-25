import matplotlib.pyplot as plt

# data untuk diagram area
bulan = ['Januari', 'Februari', 'Maret', 'April', 'Mei']
produk_a = [150, 200, 250, 300, 350]
produk_b = [100, 150, 200, 250, 300]
produk_c = [50, 100, 150, 200, 250]

# membuat diagram area
plt.figure(figsize=(10,6))
plt.fill_between(bulan, produk_a, color='skyblue', alpha=0.5, label='Produk A')
plt.fill_between(bulan, produk_b, color='lightgreen', alpha=0.5, label='Produk B')
plt.fill_between(bulan, produk_c, color='salmon', alpha=0.5, label='Produk C')

# menambahkan garis untuk masing-masing produk
plt.plot(bulan, produk_a, color='blue', marker='o')
plt.plot(bulan, produk_b, color='green', marker='o')
plt.plot(bulan, produk_c, color='red', marker='o')

# menambahkan judul dan label sumbu
plt.title('Penjualan Produk per Bulan')
plt.xlabel('Bulan')
plt.ylabel('Jumlah Penjualan (unit)')
plt.legend()  # menampilkan legenda

# menampilkan diagram
plt.show()