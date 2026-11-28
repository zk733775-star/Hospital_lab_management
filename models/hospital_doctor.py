from odoo import models, fields


class HospitalDoctor(models.Model):
    _name = 'hospital.doctor'
    _description = 'Hospital Doctor'

    # Doctor Information

    name = fields.Char(
        string='Doctor Name',
        required=True
    )

    specialization = fields.Char(
        string='Specialization'
    )

    phone_number = fields.Char(
        string='Phone Number'
    )

    email = fields.Char(
        string='Email'
    )

    active = fields.Boolean(
        string='Active Status',
        default=True
    )

    # Primary Department

    department_id = fields.Many2one(
        'hospital.department',
        string='Primary Department'
    )

    # Multiple Departments

    department_ids = fields.Many2many(
        'hospital.department',
        'hospital_doctor_department_rel',
        'doctor_id',
        'department_id',
        string='Departments'
    )

    # Patients Assigned to This Doctor

    patient_ids = fields.One2many(
        'hospital.patient',
        'doctor_id',
        string='Patients'
    )
