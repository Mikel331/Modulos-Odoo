from odoo import models, fields

class GameSession(models.Model):
    _name = 'game.session'
    _description = 'Sesión de Juego'

    jugador_id = fields.Many2one('res.partner', string='Jugador')
    juego = fields.Char(string='Juego')
    fecha = fields.Datetime(string='Fecha', default=fields.Datetime.now)
    duracion = fields.Float(string='Duración (minutos)')
    score = fields.Integer(string='Score')
    estado = fields.Selection([
        ('finalizada', 'Finalizada'),
        ('abandonada', 'Abandonada'),
        ('en_curso', 'En curso')
    ], string='Estado', default='en_curso')
