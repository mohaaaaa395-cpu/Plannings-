import datetime as dt
# Scénario B : Jennifer revient le ven 18 (arrêt jusqu'au 17 inclus), pas d'intérimaire.
# Semaine 1 : heures supp tant que Jennifer est absente ; semaine 2 : contrats normaux.
TITLE = 'CEDIF Saint-Antoine — Planning du 14 au 27 décembre 2026 · Scénario B : retour de Jennifer'
EMP = ['Yassine', 'Rose', 'Jennyfer', 'Emma']
CONTRAT = {'Yassine': 35, 'Rose': 35, 'Jennyfer': 25, 'Emma': 20}
CONTRAT_SEM = {0: {'Yassine': 40, 'Rose': 40, 'Jennyfer': 25, 'Emma': 25}}
LABEL_SEM = {0: {'Yassine': '35h + 5h supp', 'Rose': '35h + 5h supp', 'Jennyfer': 'contrat 25h\n(arrêt → 17/12)',
                 'Emma': '20h + 5h supp'}}
FIRST_COL = {'Yassine': 'C', 'Rose': 'K', 'Jennyfer': 'S', 'Emma': 'AA'}
H = lambda h, mi=0: ('FÉRIÉ', h * 60 + mi)
A = ('ARRÊT', 0)
W1 = [
 {'Rose': [('09:50', '14:00'), ('14:20', '18:45')], 'Emma': [('14:00', '19:40')], 'Jennyfer': A},
 {'Rose': [('09:50', '13:00'), ('13:30', '18:35')], 'Yassine': [('09:50', '14:40'), ('15:40', '18:50')],
  'Emma': [('15:20', '19:40')], 'Jennyfer': A},
 {'Emma': [('09:50', '14:50')], 'Yassine': [('10:40', '13:00'), ('14:00', '19:40')], 'Jennyfer': A},
 {'Emma': [('09:50', '15:30')], 'Yassine': [('12:00', '14:00'), ('14:20', '19:40')], 'Jennyfer': A},
 {'Rose': [('09:50', '14:00'), ('15:00', '17:50')], 'Yassine': [('10:40', '13:00'), ('14:00', '19:40')],
  'Jennyfer': [('12:25', '16:00'), ('17:00', '19:40')]},
 {'Rose': [('09:50', '14:00'), ('14:30', '18:35')], 'Yassine': [('10:40', '15:00'), ('15:20', '19:40')],
  'Jennyfer': [('12:25', '15:20'), ('16:20', '19:40')]},
 {'Rose': [('10:50', '14:00'), ('14:20', '19:05')], 'Emma': [('10:50', '15:10')],
  'Jennyfer': [('11:55', '15:30'), ('16:30', '19:10')]},
]
W2 = [  # Emma jusqu'au mer 23 ; jeu 24 fermeture 18h ; ven 25 férié (magasin fermé)
 {'Rose': [('09:50', '14:00'), ('15:00', '17:50')], 'Emma': [('12:00', '15:00'), ('16:00', '19:40')]},
 {'Rose': [('09:50', '14:00'), ('15:00', '18:50')], 'Yassine': [('09:50', '13:00'), ('14:00', '17:50')],
  'Emma': [('12:00', '15:00'), ('16:00', '19:40')]},
 {'Emma': [('09:50', '14:00'), ('15:00', '17:30')], 'Jennyfer': [('12:25', '15:00'), ('16:00', '19:40')]},
 {'Rose': [('09:50', '13:00'), ('14:00', '17:50')], 'Yassine': [('11:00', '14:00'), ('14:40', '18:00')],
  'Jennyfer': [('11:05', '15:20'), ('16:00', '18:00')]},
 {'Rose': H(7), 'Yassine': H(7), 'Jennyfer': H(6, 15)},
 {'Yassine': [('09:50', '13:00'), ('14:00', '17:30')], 'Jennyfer': [('12:25', '15:00'), ('16:00', '19:40')]},
 {'Yassine': [('10:50', '14:00'), ('14:20', '19:10')], 'Rose': [('11:00', '14:30'), ('15:30', '18:00')]},
]
SPECIAL = {dt.date(2026, 12, 24): ('09:50', '18:00')}
WEEKS = [(dt.date(2026, 12, 14), W1), (dt.date(2026, 12, 21), W2)]
NOTES = []
