from odoo import models, fields


class HospitalDepartment(models.Model):
    _name = 'hospital.department'
    _description = 'Hospital Department'

    # Department Information

    name = fields.Char(
        string='Department Name',
        required=True
    )

    department_code = fields.Char(
        string='Department Code'
    )

    active = fields.Boolean(
        string='Active Status',
        default=True
    )

    # Relationship with Doctors
    doctor_ids = fields.Many2many(
        'hospital.doctor',
        'hospital_doctor_department_rel',
        'department_id',
        'doctor_id',
        string='Doctors'
    )
