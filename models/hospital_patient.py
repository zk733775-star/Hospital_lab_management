from odoo import models, fields


class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patient'

    # Patient Information

    name = fields.Char(
        string='Patient Name',
        required=True
    )

    patient_code = fields.Char(
        string='Patient Code',
        required=True
    )

    age = fields.Integer(
        string='Age'
    )

    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
            ('other', 'Other'),
        ],
        string='Gender'
    )

    phone = fields.Char(
        string='Phone Number'
    )

    email = fields.Char(
        string='Email'
    )

    date_of_birth = fields.Date(
        string='Date of Birth'
    )

    active = fields.Boolean(
        string='Active Status',
        default=True
    )

    notes = fields.Text(
        string='Notes'
    )

    doctor_id = fields.Many2one(
        'hospital.doctor',
        string='Doctor'
    )
    lab_request_ids = fields.One2many(
        'hospital.lab.request',
        'patient_id',
        string='Laboratory Requests'
    )
