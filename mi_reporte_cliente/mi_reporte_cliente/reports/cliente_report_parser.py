from odoo import models, api

class InvoiceReportParser(models.AbstractModel):
    _name = 'report.mi_reporte_cliente.reporte_factura_custom'
    _description = 'Reporte Personalizado de Factura'

    def _get_articulo_mas_caro(self, invoice):
        """
        Busca la línea de factura con el precio unitario más alto.
        Esto alimenta la sección de "Artículo Más Caro" en el reporte.
        """
        lines = invoice.invoice_line_ids
        
        if not lines:
            return {'producto': 'N/A', 'precio': 0.0}

        # Encuentra la línea con el price_unit máximo
        linea_mas_cara = max(lines, key=lambda l: l.price_unit)

        return {
            'producto': linea_mas_cara.product_id.name or linea_mas_cara.name,
            'precio': linea_mas_cara.price_unit
        }

    def _get_articulo_mas_vendido(self, invoice):
        """
        Busca la línea de factura con la mayor cantidad de unidades.
        """
        lines = invoice.invoice_line_ids
        
        if not lines:
            return {'producto': 'N/A', 'cantidad': 0}

        # Encuentra la línea con la quantity máxima
        linea_mas_cantidad = max(lines, key=lambda l: l.quantity)

        return {
            'producto': linea_mas_cantidad.product_id.name or linea_mas_cantidad.name,
            'cantidad': linea_mas_cantidad.quantity
        }

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env['account.move'].browse(docids)
        
        datos_extra = {}
        for invoice in docs:
            # Llama a las funciones para calcular los datos extra por cada factura
            datos_extra[invoice.id] = {
                'mas_caro': self._get_articulo_mas_caro(invoice),
                'mas_vendido': self._get_articulo_mas_vendido(invoice),
            }

        return {
            'doc_ids': docids,
            'doc_model': 'account.move',
            'docs': docs,
            'datos_extra': datos_extra, # Diccionario de datos extra inyectado en el reporte
        }