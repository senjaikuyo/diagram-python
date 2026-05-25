import matplotlib.pyplot as plt

produk = ['Produk A', 'Produk B', 'Produk C', 'Produk D', 'Produk E']
penjualan = [150, 200, 120, 180, 160]

plt.figure(figsize=(8, 5))
plt.bar(produk, penjualan, color='skyblue')

plt.title('Penjualan Produk di Bulan Januari')
plt.xlabel('Produk')
plt.ylabel('Jumlah Penjualan (unit)')

plt.show()