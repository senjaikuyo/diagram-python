import matplotlib.pyplot as plt

labels = ['Produk A', 'Produk B', 'Produk C', 'Produk D']
sizes = [150, 200, 120, 180]
colors = ['gold', 'skyblue', 'lightcoral', 'limegreen']

plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, colors=colors,
        autopct='%1.1f%%', startangle=140)

plt.title('Penjualan Produk')
plt.show()