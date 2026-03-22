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
        size=30,
        help='Custom field with special rules',
    )

    @api.depends('responsible_id')
    def _depends_responsible_id(self):
        if not self.responsible_id:
            return

    @api.model
    def _generate_random_string(self, length=10):
        return ''.join(random.choices(string.ascii_letters, k=length))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'new_field' not in vals:
                vals['new_field'] = self._generate_random_string()
        return super().create(vals_list)

    @api.onchange('order_line', 'date_order')
    def _onchange_update_new_field(self):
        if not self.new_field:
            return
        date_str = super(self.date_order.strftime('%d/%m/%Y %H:%M:%S'))
        total = self.amount_total
        self.new_field = f'{date_str} + {total:.2f}'

    @api.constrains('new_field')
    def _check_new_field_length(self):
        for rec in self:
            if rec.new_field and len(rec.new_field) > 30:
                raise ValidationError(
                    _('Длина текста должна быть меньше 30 символов!')
                )
