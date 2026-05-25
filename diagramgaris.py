import matplotlib.pyplot as plt

bulan = ['Januari', 'Februari', 'Maret', 'April', 'Mei']
penjualan = [150, 180, 170, 200, 220]

plt.figure(figsize=(8, 5))
plt.plot(bulan, penjualan, marker='o', color='b', linestyle='-')

plt.title('Penjualan Produk per Bulan')
plt.xlabel('Bulan')
plt.ylabel('Jumlah Penjualan (unit)')

plt.grid(True)
plt.show()