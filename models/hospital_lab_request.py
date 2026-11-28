from odoo import models, fields


class HospitalLabRequest(models.Model):
    _name = 'hospital.lab.request'
    _description = 'Hospital Laboratory Request'

    # Request Information

    name = fields.Char(
        string='Request Reference',
        required=True,
        default='New'
    )

    request_date = fields.Date(
        string='Request Date',
        default=fields.Date.today
    )

    # Patient Relationship

    patient_id = fields.Many2one(
        'hospital.patient',
        string='Patient',
        required=True
    )

    # Doctor Relationship

    doctor_id = fields.Many2one(
        'hospital.doctor',
        string='Doctor',
        required=True
    )

    # Laboratory Test Relationship

    test_ids = fields.Many2many(
        'hospital.lab.test',
        string='Laboratory Tests'
    )
