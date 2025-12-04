from odoo import models, api

class InvoiceReportParser(models.AbstractModel):
    # Nota el cambio en el nombre: ahora referenciamos al nuevo ID del reporte de factura
    _name = 'report.mi_reporte_cliente.reporte_factura_custom'
    _description = 'Reporte Personalizado de Factura'

    def _get_articulo_mas_caro(self, invoice):
        """
        Busca la línea de factura con el precio unitario más alto
        dentro de la factura actual.
        """
        # Filtramos para evitar líneas que sean notas o secciones (display_type != False)
        lines = invoice.invoice_line_ids.filtered(lambda l: not l.display_type)
        
        if not lines:
            return {'producto': 'N/A', 'precio': 0.0}

        # Ordenamos las líneas en Python por precio (más eficiente para una sola factura)
        linea_mas_cara = max(lines, key=lambda l: l.price_unit)

        return {
            'producto': linea_mas_cara.product_id.name or linea_mas_cara.name,
            'precio': linea_mas_cara.price_unit
        }

    def _get_articulo_mas_vendido(self, invoice):
        """
        En el contexto de una sola factura, 'más vendido' se interpreta como
        la línea con mayor cantidad de unidades.
        """
        lines = invoice.invoice_line_ids.filtered(lambda l: not l.display_type)
        
        if not lines:
            return {'producto': 'N/A', 'cantidad': 0}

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
            datos_extra[invoice.id] = {
                'mas_caro': self._get_articulo_mas_caro(invoice),
                'mas_vendido': self._get_articulo_mas_vendido(invoice),
            }

        return {
            'doc_ids': docids,
            'doc_model': 'account.move',
            'docs': docs,
            'datos_extra': datos_extra,
        }