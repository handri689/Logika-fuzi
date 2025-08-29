#Sebastianus Handri Turino
#21120051

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

#Di sini, kita mendefinisikan dua variabel input fuzzy:
#loyalitas dengan rentang nilai 0 hingga 100.
#kinerja dengan rentang nilai 0 hingga 10.

loyalitas = ctrl.Antecedent(np.arange(0, 101, 1), 'loyalitas')
kinerja = ctrl.Antecedent(np.arange(0, 11, 1), 'kinerja')


# Kita mendefinisikan fungsi keanggotaan (membership functions) untuk variabel loyalitas:

#rendah: nilai rendah dengan titik puncak pada 0 dan 50.
#sedang: nilai sedang dengan titik puncak pada 50.
#tinggi: nilai tinggi dengan titik puncak pada 100.
bonus = ctrl.Consequent(np.arange(0, 21, 1), 'bonus')


#Kita mendefinisikan fungsi keanggotaan (membership functions) untuk variabel loyalitas:

#rendah: nilai rendah dengan titik puncak pada 0 dan 50.
#sedang: nilai sedang dengan titik puncak pada 50.
#tinggi: nilai tinggi dengan titik puncak pada 100.
# Membership function untuk Loyalitas
loyalitas['rendah'] = fuzz.trimf(loyalitas.universe, [0, 0, 50])
loyalitas['sedang'] = fuzz.trimf(loyalitas.universe, [25, 50, 75])
loyalitas['tinggi'] = fuzz.trimf(loyalitas.universe, [50, 100, 100])

#Kita mendefinisikan fungsi keanggotaan untuk variabel kinerja:

#buruk: nilai rendah dengan titik puncak pada 0 dan 5.
#cukup: nilai sedang dengan titik puncak pada 5.
#baik: nilai tinggi dengan titik puncak pada 10.
# Membership function untuk Kinerja
kinerja['buruk'] = fuzz.trimf(kinerja.universe, [0, 0, 5])
kinerja['cukup'] = fuzz.trimf(kinerja.universe, [2.5, 5, 7.5])
kinerja['baik'] = fuzz.trimf(kinerja.universe, [5, 10, 10])


#Kita mendefinisikan fungsi keanggotaan untuk variabel bonus:

#kecil: nilai rendah dengan titik puncak pada 0 dan 10.
#sedang: nilai sedang dengan titik puncak pada 10.
#besar: nilai tinggi dengan titik puncak pada
# Membership function untuk Bonus
bonus['kecil'] = fuzz.trimf(bonus.universe, [0, 0, 10])
bonus['sedang'] = fuzz.trimf(bonus.universe, [5, 10, 15])
bonus['besar'] = fuzz.trimf(bonus.universe, [10, 20, 20])

# Definisi aturan-aturan fuzzy
rule1 = ctrl.Rule(loyalitas['rendah'] | kinerja['buruk'], bonus['kecil'])
rule2 = ctrl.Rule(loyalitas['sedang'] & kinerja['cukup'], bonus['sedang'])
rule3 = ctrl.Rule(loyalitas['tinggi'] | kinerja['baik'], bonus['besar'])

# Pembuatan sistem kontrol
bonus_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
bonus_simulasi = ctrl.ControlSystemSimulation(bonus_ctrl)

# Simulasi untuk nilai input tertentu
bonus_simulasi.input['loyalitas'] = 70
bonus_simulasi.input['kinerja'] = 8

# Menjalankan simulasi
bonus_simulasi.compute()

print(f"Bonus yang diberikan: {bonus_simulasi.output['bonus']}")

# Visualisasi hasil
loyalitas.view(sim=bonus_simulasi)
kinerja.view(sim=bonus_simulasi)
bonus.view(sim=bonus_simulasi)
