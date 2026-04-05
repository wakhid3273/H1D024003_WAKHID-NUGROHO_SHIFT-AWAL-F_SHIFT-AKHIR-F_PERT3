import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan     = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga_peritem  = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga_peritem')
profit         = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')
stok_makanan   = ctrl.Consequent(np.arange(0, 1001, 1), 'stok_makanan')

# Barang Terjual
barang_terjual['rendah'] = fuzz.trimf(barang_terjual.universe, [0, 0, 50])
barang_terjual['sedang'] = fuzz.trimf(barang_terjual.universe, [25, 50, 75])
barang_terjual['tinggi'] = fuzz.trimf(barang_terjual.universe, [50, 100, 100])

# Permintaan
permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 150])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [75, 150, 225])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [150, 300, 300])

# Harga per Item
harga_peritem['murah']  = fuzz.trimf(harga_peritem.universe, [0, 0, 50000])
harga_peritem['sedang'] = fuzz.trimf(harga_peritem.universe, [25000, 50000, 75000])
harga_peritem['mahal']  = fuzz.trimf(harga_peritem.universe, [50000, 100000, 100000])

# Profit
profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 2000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 3000000])
profit['tinggi'] = fuzz.trimf(profit.universe, [2000000, 4000000, 4000000])

# Stok Makanan
stok_makanan['sedang'] = fuzz.trimf(stok_makanan.universe, [0, 500, 1000])
stok_makanan['banyak'] = fuzz.trimf(stok_makanan.universe, [500, 1000, 1000])

aturan1 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga_peritem['murah'] & profit['tinggi'], stok_makanan['banyak'])
aturan2 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga_peritem['murah'] & profit['sedang'], stok_makanan['sedang'])
aturan3 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['sedang'] & harga_peritem['murah'] & profit['sedang'], stok_makanan['sedang'])
aturan4 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga_peritem['murah'] & profit['sedang'], stok_makanan['sedang'])
aturan5 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga_peritem['murah'] & profit['tinggi'], stok_makanan['banyak'])
aturan6 = ctrl.Rule(barang_terjual['rendah'] & permintaan['rendah'] & harga_peritem['sedang'] & profit['sedang'], stok_makanan['sedang'])

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5, aturan6])
system = ctrl.ControlSystemSimulation(engine)

system.input['barang_terjual'] = 80
system.input['permintaan']     = 255
system.input['harga_peritem']  = 25000
system.input['profit']         = 3500000
system.compute()
print(system.output['stok_makanan'])

stok_makanan.view(sim=system)
input("Tekan ENTER untuk melanjutkan")