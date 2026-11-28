from odoo import models, fields


class HospitalLabTest(models.Model):
    _name = 'hospital.lab.test'
    _description = 'Hospital Laboratory Test'

    # Laboratory Test Information

    name = fields.Char(
        string='Test Name',
        required=True
    )

    test_code = fields.Char(
        string='Test Code'
    )

    description = fields.Text(
        string='Test Description'
    )

    price = fields.Float(
        string='Price',
        default=0.0
    )

    sample_type = fields.Selection(
        [
            ('blood', 'Blood'),
            ('urine', 'Urine'),
            ('stool', 'Stool'),
            ('saliva', 'Saliva'),
            ('other', 'Other'),
        ],
        string='Sample Type'
    )

    active = fields.Boolean(
        string='Active Status',
        default=True
    )
