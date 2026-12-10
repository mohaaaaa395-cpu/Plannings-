import datetime as dt
TITLE = 'CEDIF Saint-Antoine — Planning du 14 décembre 2026 au 3 janvier 2027'
EMP = ['Yassine', 'Rose', 'Jennyfer', 'Emma', 'Salia']
CONTRAT = {'Yassine': 35, 'Rose': 35, 'Jennyfer': 25, 'Emma': 20, 'Salia': 20}
# Semaine 1 : heures supp (Jennyfer en arrêt jusqu'au 17) ; semaine 3 : Emma partie
CONTRAT_SEM = {0: {'Yassine': 40, 'Rose': 40, 'Jennyfer': 25, 'Emma': 25, 'Salia': 20},
               2: {'Yassine': 35, 'Rose': 35, 'Jennyfer': 25, 'Salia': 20}}
LABEL_SEM = {0: {'Yassine': '35h + 5h supp', 'Rose': '35h + 5h supp', 'Jennyfer': 'contrat 25h\n(arrêt → 17/12)',
                 'Emma': '20h + 5h supp', 'Salia': 'intérim 20h'},
             1: {'Salia': 'intérim 20h'}, 2: {'Salia': 'intérim 20h'}}
FIRST_COL = {'Yassine': 'C', 'Rose': 'K', 'Jennyfer': 'S', 'Salia': 'AA', 'Emma': 'AI'}
FER = ('FÉRIÉ', 0)
def H(h, mi=0): return ('FÉRIÉ', h * 60 + mi)   # férié tombant sur un jour travaillé : heures comptées

# Semaine 1 : Jennyfer en arrêt jusqu'au jeu 17 inclus -> heures supp (Yassine/Rose 40h, Emma 25h)
W1 = [
 {'Rose': [('09:50', '14:00'), ('14:30', '18:35')], 'Salia': [('11:30', '16:30')], 'Emma': [('14:40', '19:40')],
  'Jennyfer': ('ARRÊT', 0)},
 {'Rose': [('09:50', '13:00'), ('13:30', '18:35')], 'Yassine': [('09:50', '14:40'), ('15:40', '18:50')],
  'Emma': [('14:40', '19:40')], 'Salia': [('14:40', '19:40')], 'Jennyfer': ('ARRÊT', 0)},
 {'Emma': [('09:50', '14:50')], 'Yassine': [('10:40', '13:00'), ('14:00', '19:40')], 'Salia': [('14:40', '19:40')],
  'Jennyfer': ('ARRÊT', 0)},
 {'Rose': [('09:50', '14:00'), ('14:30', '18:35')], 'Salia': [('11:30', '16:30')], 'Emma': [('14:40', '19:40')],
  'Jennyfer': ('ARRÊT', 0)},
 {'Rose': [('09:50', '14:00'), ('15:00', '17:50')], 'Yassine': [('10:40', '13:00'), ('14:00', '19:40')],
  'Jennyfer': [('12:25', '16:00'), ('17:00', '19:40')]},
 {'Rose': [('09:50', '14:00'), ('14:30', '18:35')], 'Yassine': [('10:40', '15:00'), ('15:20', '19:40')],
  'Jennyfer': [('12:25', '15:20'), ('16:20', '19:40')]},
 # Dimanche : jamais l'intérimaire
 {'Yassine': [('10:50', '14:30'), ('15:30', '19:10')], 'Emma': [('10:50', '15:50')],
  'Jennyfer': [('11:55', '15:30'), ('16:30', '19:10')]},
]
# Semaine 2 : retour aux contrats normaux ; Emma jusqu'au mer 23 ; ven 25 férié (magasin fermé)
W2 = [
 {'Rose': [('09:50', '14:00'), ('15:00', '17:50')], 'Emma': [('12:00', '15:00'), ('16:00', '19:40')],
  'Salia': [('14:40', '19:40')]},
 {'Rose': [('09:50', '14:00'), ('15:00', '18:50')], 'Yassine': [('09:50', '13:00'), ('14:00', '17:50')],
  'Emma': [('12:00', '15:00'), ('16:00', '19:40')], 'Salia': [('14:40', '19:40')]},
 {'Emma': [('09:50', '14:00'), ('15:00', '17:30')],
  'Jennyfer': [('12:25', '15:00'), ('16:00', '19:40')], 'Salia': [('14:40', '19:40')]},
 {'Rose': [('09:50', '13:00'), ('14:00', '17:50')], 'Yassine': [('11:00', '14:00'), ('14:40', '18:00')],
  'Jennyfer': [('11:05', '15:20'), ('16:00', '18:00')]},
 {'Rose': H(7), 'Yassine': H(7), 'Jennyfer': H(6, 15), 'Salia': FER},
 {'Yassine': [('09:50', '13:00'), ('14:00', '17:30')], 'Jennyfer': [('12:25', '15:00'), ('16:00', '19:40')],
  'Salia': [('14:40', '19:40')]},
 {'Yassine': [('10:50', '14:00'), ('14:20', '19:10')], 'Rose': [('11:00', '14:30'), ('15:30', '18:00')]},
]
# Semaine 3 : sans Emma ; ven 1er janvier férié (magasin fermé) ; dim 3 = dimanche de janvier de Jennyfer
W3 = [
 {'Rose': [('09:50', '13:00'), ('14:00', '17:50')], 'Salia': [('12:00', '17:00')], 'Jennyfer': [('16:00', '19:40')]},
 {'Rose': [('09:50', '14:00'), ('15:00', '17:50')], 'Yassine': [('09:50', '13:00'), ('14:00', '17:50')],
  'Jennyfer': [('16:00', '19:40')]},
 {'Rose': [('09:50', '14:00'), ('15:00', '17:50')], 'Yassine': [('12:00', '15:00'), ('16:00', '19:40')],
  'Salia': [('14:40', '19:40')]},
 {'Rose': [('09:50', '13:00'), ('14:00', '17:50')], 'Salia': [('12:00', '17:00')], 'Jennyfer': [('14:25', '18:00')]},
 {'Rose': H(7), 'Yassine': H(7), 'Jennyfer': H(6, 15), 'Salia': FER},
 {'Yassine': [('09:50', '13:00'), ('13:30', '17:00')], 'Salia': [('13:00', '18:00')], 'Jennyfer': [('16:00', '19:40')]},
 {'Yassine': [('10:50', '15:00'), ('15:40', '19:10')], 'Jennyfer': [('15:00', '19:10')]},
]
# 24 et 31 décembre : fermeture à 18h
SPECIAL = {dt.date(2026, 12, 24): ('09:50', '18:00'), dt.date(2026, 12, 31): ('09:50', '18:00')}
WEEKS = [(dt.date(2026, 12, 14), W1), (dt.date(2026, 12, 21), W2), (dt.date(2026, 12, 28), W3)]
NOTES = []
