import array

# 'i' indica que solo acepta números enteros (signed int), como int[] en Java
festivos = array.array('i', [25, 1, 6])

for i in range(len(festivos)):
    print(f"Festivo {i + 1}: día {festivos[i]}")
