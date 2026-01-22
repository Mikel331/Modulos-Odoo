from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    nickname = fields.Char(string='Nickname')
    avatar = fields.Binary(string='Avatar')
    nivel = fields.Integer(string='Nivel', default=1)
    puntos = fields.Integer(string='Puntos acumulados', default=0)
    logros = fields.Text(string='Logros desbloqueados')