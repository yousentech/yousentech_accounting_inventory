
{
    'name': 'yousentech_accounting_inventory',
    'category': 'Account',
    'summary': """ Enhances the sales order process by integrating analytical accounts into the shipment level for each item. 
                  It streamlines the accounting entries associated with shipments and ensures accurate financial tracking,.""",
    'description': """
    * Analytical and Expense Account Fields: The module displays the analytical account 
        and expense account fields if the shipment is classified as an expense.
    * Transmission of Analytical Accounts: Upon approval of the shipment, the analytical account corresponding to each item is sent 
        to their respective entries in the daily accounting records.
    * Replacement of Debtor Account: After the shipment is approved, 
        any debtor account created in the entry is replaced with the expense account, if applicable.""",
    'author': 'yousen tech Techno Solutions, Odoo SA',
    'website': "https://www.qimamhd.com",
    'company': 'yousen Techno Solutions',
    'maintainer': 'yousen Techno Solutions',
    'depends': ['base','sale','stock','stock_account','account'],

    'data': [
        'views/stock_picking.xml',
    ],
    'assets':{
        'web.assets_backend': [],
    },
    'images': ['static/description/icon.png'],

    'license': 'LGPL-3',
    'sequence': '-100',
    'installable': True,
    'auto_install': False,
    'application': True,
}
