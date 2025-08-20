from odoo import models,fields, _

class stock_move(models.Model):
    _inherit = 'stock.move'
    
    analytic_distribution = fields.Json(string="Analytical Account")
    analytic_precision = fields.Integer(store=False,default=lambda self: self.env["decimal.precision"].precision_get("Percentage Analytic"))

    def _get_new_picking_values(self):
        res = super(stock_move, self)._get_new_picking_values()
        sale_order = self.env['sale.order'].search([('name', '=', res['origin'])])
        for line in sale_order.order_line:
            if line.order_id.analytic_account_id:
                analytic_account_id = line.order_id.analytic_account_id.id
                analytic_account_id = str(analytic_account_id)
                self.analytic_distribution =  {analytic_account_id: 100}

            
        return res
     
  
    