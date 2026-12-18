# -*- coding: utf-8 -*-

from odoo import models, fields


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    compra_tipo = fields.Selection(
        selection=[('nacional', 'Nacional'), ('internacional', 'Internacional')],
        string="Tipo de compra",
    )
    prueba = fields.Char(string="Referencia interna")
    desea_ref_banco = fields.Boolean(
        string="Desea agregar la referencia del banco",
        default=False,
    )
    ref_banco = fields.Char(string="Referencia del banco")
    fecha_prevista = fields.Datetime(related="write_date", string="Fecha prevista")

    # 19.0-neutralized: lógica deshabilitada hasta decisión final del cliente en rama 19.0.
    # - Redefinición de `name`: cubierta por el estándar en 19.
    # - `_function_factura` (@api.onchange('partner_ref')): en 19 existe `duplicated_order_ids`.


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    # 19.0-neutralized: campo no almacenado conservado como related sin lógica por si
    # alguna vista o reporte en BD lo referencia.
    imagen_producto = fields.Image(related="product_id.image_512", string="Imagen")


# 19.0-neutralized: `AccountIncoterms.name_get` removido en Odoo 17+ (reemplazado por
# `_compute_display_name`). Se omite hasta confirmar con el cliente si lo requiere en 19.0.
