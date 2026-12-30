import frappe
from frappe import _
from urllib.parse import urlsplit

def public_image(value):
    if not value or not value.startswith("/files/") or urlsplit(value).netloc:
        return None
    if frappe.db.exists("File", {"file_url": value, "is_private": 0}):
        return value
    return None

def get_context(context):
    context.no_cache = 1
    context.title = _("Properties")
    filters = {"portal_published": 1, "listing_status": "Active"}
    kind = frappe.form_dict.get("type")
    if kind in ("For Sale", "For Rent"):
        filters["listing_type"] = kind
    context.kind = kind if kind in ("For Sale", "For Rent") else ""
    try:
        page = max(1, min(10000, int(frappe.form_dict.get("page") or 1)))
    except (ValueError, TypeError):
        page = 1
    rows = frappe.get_all("Property Listing", filters=filters,
        fields=["name", "listing_title", "listing_type", "asking_price", "featured_image"],
        order_by="modified desc, name desc", limit_start=(page-1)*24, limit_page_length=25)
    context.has_next = len(rows) > 24
    context.page = page
    context.listings = rows[:24]
    for row in context.listings:
        row.featured_image = public_image(row.featured_image)
