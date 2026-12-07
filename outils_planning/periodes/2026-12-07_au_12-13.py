import datetime as dt
TITLE = 'CEDIF Saint-Antoine — Planning du 8 au 13 décembre 2026 (lundi 7 déjà travaillé)'
EMP = ['Yassine', 'Rose', 'Emma', 'Salia']
# Heures visées cette semaine : contrat + 5h supplémentaires (Salia : intérim 20h)
CONTRAT = {'Yassine': 40, 'Rose': 40, 'Emma': 25, 'Salia': 20}
LABEL = {'Yassine': '35h + 5h supp', 'Rose': '35h + 5h supp', 'Emma': '20h + 5h supp', 'Salia': 'intérim 20h'}
# Modèle magasin : Emma dans la colonne de Jenny, Salia dans celle de Sara
FIRST_COL = {'Yassine': 'C', 'Rose': 'K', 'Emma': 'S', 'Salia': 'AA'}

W = [
 # Lundi 7 : déjà travaillé (inchangé)
 {'Emma': [('09:50', '14:00'), ('15:00', '17:30')], 'Yassine': [('11:40', '15:00'), ('16:00', '19:40')]},
 # Mardi 8 : Yassine en repos, Rose ouvre et passe la commande seule ; Salia en renfort, Emma ferme
 {'Rose': [('09:50', '13:00'), ('14:00', '18:50')], 'Salia': [('11:00', '16:00')],
  'Emma': [('12:30', '15:30'), ('16:00', '19:40')]},
 # Mercredi 9 : Rose + Emma ouvrent, Yassine ferme
 {'Rose': [('09:50', '13:00'), ('14:00', '19:10')], 'Emma': [('09:50', '15:30')],
  'Yassine': [('11:40', '14:00'), ('15:00', '19:40')]},
 # Jeudi 10 : Rose en repos (elle fait le dimanche) ; Emma ouvre, Yassine + Salia ferment
 {'Emma': [('09:50', '13:00'), ('13:30', '16:20')], 'Yassine': [('11:40', '15:00'), ('16:00', '19:40')],
  'Salia': [('14:40', '19:40')]},
 # Vendredi 11 (Emma indispo)
 {'Rose': [('09:50', '14:00'), ('15:00', '18:50')], 'Salia': [('12:00', '17:00')],
  'Yassine': [('13:20', '15:00'), ('15:20', '19:40')], 'Emma': ('INDISPONIBLE', 0)},
 # Samedi 12 (Emma indispo)
 {'Rose': [('09:50', '14:00'), ('15:00', '18:50')], 'Salia': [('12:00', '17:00')],
  'Yassine': [('14:00', '19:40')], 'Emma': ('INDISPONIBLE', 0)},
 # Dimanche 13 : Yassine + Rose (pauses décalées ; Emma indispo)
 {'Rose': [('10:50', '14:00'), ('14:20', '18:50')], 'Yassine': [('10:50', '14:30'), ('15:30', '19:10')],
  'Emma': ('INDISPONIBLE', 0)},
]
WEEKS = [(dt.date(2026, 12, 7), W)]
NOTES = []
