import matplotlib.pyplot as plt

nilai = [55, 70, 65, 85, 90, 75, 60, 80, 70, 95, 50, 60, 85, 65]

plt.figure(figsize=(8, 5))
plt.hist(nilai, bins=5, color='skyblue', edgecolor='black')

plt.title('Distribusi Nilai Ujian Siswa')
plt.xlabel('Nilai')
plt.ylabel('Frekuensi')

plt.show()