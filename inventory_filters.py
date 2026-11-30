"""Reusable, UI-independent search and filter rules for inventory tables."""

OWN_STATUSES = (
    "all",
    "in_stock",
    "out_of_stock",
    "shortage",
    "surplus",
    "expired",
    "at_target",
)
SHARED_STATUSES = ("all", "available", "unavailable")





def parse_filters(query="", category="", status="all", *, shared=False):
    """Normalize and bound inventory search parameters."""
    valid_statuses = SHARED_STATUSES if shared else OWN_STATUSES
    cleaned_status = str(status or "all").strip().lower()
    return {
        "q": str(query or "").strip()[:100],
        "category": str(category or "").strip()[:60],
        "status": cleaned_status if cleaned_status in valid_statuses else "all",
    }


def filter_inventory(rows, filters, *, shared=False):
    """Filter one bank's inventory without mixing records across banks."""
    query = filters["q"].casefold()
    category = filters["category"].casefold()
    status = filters["status"]
    filtered = []

    for item in rows:
        if query and not any(
            query in str(item.get(key, "")).casefold()
            for key in ("item_name", "category", "unit")
        ):
            continue
        if category and str(item.get("category", "")).casefold() != category:
            continue




        if shared:
            available = item.get("available", 0)
            if status == "available" and available <= 0:
                continue
            if status == "unavailable" and available > 0:
                continue



        else:
            quantity = item.get("quantity", 0)
            if status == "in_stock" and quantity <= 0:
                continue
            if status == "out_of_stock" and quantity != 0:
                continue
            if status == "shortage" and item.get("shortage", 0) <= 0:
                continue
            if status == "surplus" and item.get("surplus", 0) <= 0:
                continue
            if status == "expired" and not item.get("expired", False):
                continue
            if status == "at_target" and (
                item.get("shortage", 0)
                or item.get("surplus", 0)
                or item.get("expired", False)
            ):
                continue

        filtered.append(item)

    return filtered


def categories_for(rows):
    """Return the case-insensitively sorted categories present in these rows."""
    return sorted(
        {str(item["category"]) for item in rows if item.get("category")},
        key=str.casefold,
    )



def shared_inventory_view(rows):
    """Expose only the item fields and exchangeable surplus for another bank."""
    return [
        {
            "item_id": item["item_id"],
            "item_name": item["item_name"],
            "category": item["category"],
            "unit": item["unit"],
            "available": item["surplus"],
        }
        for item in rows
    ]