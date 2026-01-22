{
    'name': 'Game Players',
    'version': '1.0',
    'category': 'Games',
    'summary': 'Extiende contactos con información de jugadores',
    'description': 'Agrega campos y widgets para jugadores: nickname, avatar, nivel, puntos, logros.',
    'author': 'Tu Nombre',
    'depends': ['base', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_views.xml',
        'views/game_widgets.xml',
    ],
    'installable': True,
    'application': False,
}