{
    'name': 'Game Sessions',
    'version': '1.0',
    'category': 'Games',
    'summary': 'Gestión de partidas y resultados de jugadores',
    'description': 'Controla sesiones de juego, puntuaciones, estado y vistas kanban.',
    'author': 'Tu Nombre',
    'depends': ['base', 'game_players'],
    'data': [
        'security/ir.model.access.csv',
        'views/game_session_views.xml',
    ],
    'installable': True,
    'application': False,
}
