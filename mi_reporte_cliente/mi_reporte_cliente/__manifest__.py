{
    'name': "Reporte Estadístico de Cliente con boostrap",
    'version': '18.0.0.1',
    'category': 'Sales/Reporting',
    'summary': 'Reporte personalizado para mostrar estadísticas de venta por cliente.',
    'description': """
        Módulo para generar un reporte en PDF de clientes que incluye
        sus datos básicos, el artículo más caro comprado y el artículo más vendido.
    """,
    'author': "ESGD",
    'depends': ['base', 'account'],
    'data': [
        'reports/report_definition.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}