import matplotlib.pyplot as plt

# data untuk diagram pencar
tinggi = [150, 160, 165, 170, 175, 180]   # sumbu x
berat = [50, 60, 65, 70, 75, 80]          # sumbu y

# membuat diagram pencar
plt.figure(figsize=(8,5))
plt.scatter(tinggi, berat, color='blue', marker='o')

# menambahkan judul dan label sumbu
plt.title('Hubungan Tinggi dan Berat Badan')
plt.xlabel('Tinggi (cm)')
plt.ylabel('Berat (kg)')

# menampilkan diagram
plt.show()