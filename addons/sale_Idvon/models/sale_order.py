from odoo import models, fields, api, _
import random
import string
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    responsible_id = fields.Many2one(
        'hr.employee',
        string='Ответственный за выдачу товара',
        required=True,
    )
    new_field = fields.Char(
        string='New Field',
        help='Custom field with special rules',
        default=lambda self: ''.join(random.choices(string.ascii_letters, k=10)),
        change_default=True,
        compute='_update_new_field',
    )

    @api.depends('responsible_id')
    def _depends_responsible_id(self):
        if not self.responsible_id:
            return

    @api.depends('order_line', 'date_order')
    def _update_new_field(self):
        if self.order_line and self.date_order:
            total = sum(line.price_subtotal for line in self.order_line)
            date_str = fields.Datetime.to_string(self.date_order)
            self.new_field = f"{date_str} + {total:.2f}"

    @api.constrains('new_field')
    def _check_new_field_length(self):
        for rec in self:
            if rec.new_field and len(rec.new_field) > 30:
                raise ValidationError(
                    _('Длина текста New Field должна быть меньше 30 символов!')
                )
