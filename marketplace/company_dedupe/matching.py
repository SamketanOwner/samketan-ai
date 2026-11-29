def dedupe_leads(new_leads, existing_leads):
    """FIX 8: Never message the same company twice. Normalises company
    names and drops anything already present in a previously-downloaded
    leads CSV the user re-uploads."""
    def norm(name):
        return "".join(ch for ch in str(name or "").lower() if ch.isalnum())
    seen = {norm(l.get("company", "")) for l in existing_leads}
    fresh, duplicates = [], []
    for lead in new_leads:
        key = norm(lead.get("company", ""))
        if key and key in seen:
            duplicates.append(lead)
        else:
            fresh.append(lead)
            seen.add(key)
    return fresh, duplicates
