import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

kejelasan_informasi   = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_informasi')
kejelasan_persyaratan = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_persyaratan')
kemampuan_petugas     = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuan_petugas')
ketersediaan_sarpras  = ctrl.Antecedent(np.arange(0, 101, 1), 'ketersediaan_sarpras')

kepuasan_pelayanan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan_pelayanan')

for var in [kejelasan_informasi, kejelasan_persyaratan, kemampuan_petugas, ketersediaan_sarpras]:
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 0, 60, 75])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe,  [60, 75, 90])
    var['memuaskan']       = fuzz.trapmf(var.universe, [75, 90, 100, 100])

kepuasan_pelayanan['tidak_memuaskan']  = fuzz.trapmf(kepuasan_pelayanan.universe, [0,   0,   50,  75 ])
kepuasan_pelayanan['kurang_memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [50,  75,  100, 150])
kepuasan_pelayanan['cukup_memuaskan']  = fuzz.trapmf(kepuasan_pelayanan.universe, [100, 150, 250, 275])
kepuasan_pelayanan['memuaskan']        = fuzz.trapmf(kepuasan_pelayanan.universe, [250, 275, 325, 350])
kepuasan_pelayanan['sangat_memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [325, 350, 400, 400])

ki  = kejelasan_informasi
kp  = kejelasan_persyaratan
kpt = kemampuan_petugas
ks  = ketersediaan_sarpras
tm  = 'tidak_memuaskan'
km  = 'kurang_memuaskan'
cm  = 'cukup_memuaskan'
m   = 'memuaskan'
sm  = 'sangat_memuaskan'

aturan1  = ctrl.Rule(ki[tm] & kp[tm] & kpt[tm] & ks[tm], kepuasan_pelayanan[tm])
aturan2  = ctrl.Rule(ki[tm] & kp[tm] & kpt[tm] & ks[cm], kepuasan_pelayanan[tm])
aturan3  = ctrl.Rule(ki[tm] & kp[tm] & kpt[tm] & ks[m],  kepuasan_pelayanan[tm])
aturan4  = ctrl.Rule(ki[tm] & kp[tm] & kpt[cm] & ks[tm], kepuasan_pelayanan[tm])
aturan5  = ctrl.Rule(ki[tm] & kp[tm] & kpt[cm] & ks[cm], kepuasan_pelayanan[tm])
aturan6  = ctrl.Rule(ki[tm] & kp[tm] & kpt[cm] & ks[m],  kepuasan_pelayanan[cm])
aturan7  = ctrl.Rule(ki[tm] & kp[tm] & kpt[m]  & ks[tm], kepuasan_pelayanan[tm])
aturan8  = ctrl.Rule(ki[tm] & kp[tm] & kpt[m]  & ks[cm], kepuasan_pelayanan[cm])
aturan9  = ctrl.Rule(ki[tm] & kp[tm] & kpt[m]  & ks[m],  kepuasan_pelayanan[cm])
aturan10 = ctrl.Rule(ki[cm] & kp[cm] & kpt[cm] & ks[m],  kepuasan_pelayanan[m])
aturan11 = ctrl.Rule(ki[cm] & kp[cm] & kpt[m]  & ks[m],  kepuasan_pelayanan[m])
aturan12 = ctrl.Rule(ki[cm] & kp[m]  & kpt[m]  & ks[m],  kepuasan_pelayanan[sm])
aturan13 = ctrl.Rule(ki[m]  & kp[m]  & kpt[m]  & ks[m],  kepuasan_pelayanan[sm])
aturan14 = ctrl.Rule(ki[tm] & (kp[cm] | kp[m]) & kpt[tm] & (ks[tm] | ks[cm] | ks[m]), kepuasan_pelayanan[tm])
aturan15 = ctrl.Rule(ki[tm] & (kp[cm] | kp[m]) & kpt[cm] & (ks[tm] | ks[cm]),          kepuasan_pelayanan[km])
aturan16 = ctrl.Rule(ki[tm] & (kp[cm] | kp[m]) & kpt[cm] & ks[m],                       kepuasan_pelayanan[cm])
aturan17 = ctrl.Rule(ki[tm] & (kp[cm] | kp[m]) & kpt[m]  & (ks[tm] | ks[cm]),           kepuasan_pelayanan[cm])
aturan18 = ctrl.Rule(ki[tm] & (kp[cm] | kp[m]) & kpt[m]  & ks[m],                       kepuasan_pelayanan[cm])
aturan19 = ctrl.Rule((ki[cm] | ki[m]) & kp[tm] & kpt[tm] & (ks[tm] | ks[cm] | ks[m]),   kepuasan_pelayanan[tm])
aturan20 = ctrl.Rule((ki[cm] | ki[m]) & kp[tm] & kpt[cm] & (ks[tm] | ks[cm]),            kepuasan_pelayanan[km])
aturan21 = ctrl.Rule((ki[cm] | ki[m]) & kp[tm] & kpt[cm] & ks[m],                        kepuasan_pelayanan[cm])
aturan22 = ctrl.Rule((ki[cm] | ki[m]) & kp[tm] & kpt[m]  & (ks[tm] | ks[cm]),            kepuasan_pelayanan[cm])
aturan23 = ctrl.Rule((ki[cm] | ki[m]) & kp[tm] & kpt[m]  & ks[m],                        kepuasan_pelayanan[cm])
aturan24 = ctrl.Rule((ki[cm] | ki[m]) & kp[cm] & kpt[tm] & (ks[tm] | ks[cm] | ks[m]),   kepuasan_pelayanan[km])
aturan25 = ctrl.Rule((ki[cm] | ki[m]) & kp[cm] & kpt[cm] & (ks[tm] | ks[cm]),            kepuasan_pelayanan[km])
aturan26 = ctrl.Rule((ki[cm] | ki[m]) & kp[cm] & kpt[m]  & (ks[tm] | ks[cm]),            kepuasan_pelayanan[cm])
aturan27 = ctrl.Rule(ki[m]  & kp[cm] & kpt[cm] & ks[m],                                  kepuasan_pelayanan[m])
aturan28 = ctrl.Rule(ki[m]  & kp[cm] & kpt[m]  & ks[m],                                  kepuasan_pelayanan[sm])
aturan29 = ctrl.Rule((ki[cm] | ki[m]) & kp[m]  & kpt[tm] & (ks[tm] | ks[cm] | ks[m]),   kepuasan_pelayanan[km])
aturan30 = ctrl.Rule((ki[cm] | ki[m]) & kp[m]  & kpt[cm] & (ks[tm] | ks[cm]),            kepuasan_pelayanan[cm])

engine = ctrl.ControlSystem([
    aturan1,  aturan2,  aturan3,  aturan4,  aturan5,
    aturan6,  aturan7,  aturan8,  aturan9,  aturan10,
    aturan11, aturan12, aturan13, aturan14, aturan15,
    aturan16, aturan17, aturan18, aturan19, aturan20,
    aturan21, aturan22, aturan23, aturan24, aturan25,
    aturan26, aturan27, aturan28, aturan29, aturan30
])
system = ctrl.ControlSystemSimulation(engine)

system.input['kejelasan_informasi']   = 80
system.input['kejelasan_persyaratan'] = 60
system.input['kemampuan_petugas']     = 50
system.input['ketersediaan_sarpras']  = 90
system.compute()
print(system.output['kepuasan_pelayanan'])

kepuasan_pelayanan.view(sim=system)
input("Tekan ENTER untuk melanjutkan")