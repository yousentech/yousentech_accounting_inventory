from odoo import models, fields, api, _


class stock_picking(models.Model):
    _inherit = 'stock.picking'

    check_analytic_group = fields.Boolean(
        default=lambda self: self.check_analytic_group_default(), compute="check_analytic_groupp",)
    analytic_distribution = fields.Json(string="Analytical Account")
    analytic_precision = fields.Integer(
        store=False, default=lambda self: self.env["decimal.precision"].precision_get("Percentage Analytic"))

    stock_picking_expense_account_id = fields.Many2one(
        'account.account', string='Expense Account', domain="[('account_type', 'in', ['expense']),('company_id','=',company_id)]")

    # check if user has analytic group and anlytic module is installed
    def check_analytic_groupp(self):
        for rec in self:
            module = self.env["ir.module.module"].search(
                [("name", "=", "analytic")])
            if module.state == "installed":
                if self.user_has_groups("analytic.group_analytic_accounting"):
                    rec.check_analytic_group = True
                else:
                    rec.check_analytic_group = False
            else:
                rec.check_analytic_group = False

    def check_analytic_group_default(self):
        for rec in self:
            module = self.env["ir.module.module"].search(
                [("name", "=", "analytic")])
            if module.state == "installed":
                if self.user_has_groups("analytic.group_analytic_accounting"):
                    return True
                else:
                    return False

            else:
                return False

    # assign analytic_distribution from header to move_ids
    @api.onchange("analytic_distribution", "move_ids")
    def assign_analytic_distribution(self):
        for rec in self:
            if rec.move_ids:
                for line in rec.move_ids:
                    if rec.analytic_distribution:
                        line.analytic_distribution = rec.analytic_distribution

    def button_validate(self):
        res = super(stock_picking, self).button_validate()
        for record in self:
            for line in record.move_ids_without_package:
                for move_line in line.account_move_ids.line_ids.filtered(lambda x: x.product_id.id == line.product_id.id):
                    if move_line.move_id.move_type == 'entry':
                        if move_line.balance > 0 and not record.return_id:
                            if line.analytic_distribution:
                                move_line.analytic_distribution = line.analytic_distribution
                            if record.stock_picking_expense_account_id.id:
                                move_line.account_id = record.stock_picking_expense_account_id.id
                        if move_line.balance < 0 and record.return_id:
                            if line.analytic_distribution:
                                move_line.analytic_distribution = line.analytic_distribution
                            if record.stock_picking_expense_account_id.id:
                                move_line.account_id = record.stock_picking_expense_account_id.id

        return res
