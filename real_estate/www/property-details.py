import frappe
from frappe import _
from real_estate.www.properties import public_image

def get_context(context):
    context.no_cache = 1
    name = frappe.form_dict.get("id")
    row = frappe.db.get_value("Property Listing",
        {"name": name, "portal_published": 1, "listing_status": "Active"},
        ["name", "listing_title", "listing_type", "asking_price", "featured_image", "description"], as_dict=True) if name else None
    if not row:
        raise frappe.DoesNotExistError(_("Property not found"))
    row.featured_image = public_image(row.featured_image)
    row.description = frappe.utils.strip_html(row.description or "")
    context.listing = row
    context.title = row.listing_title
