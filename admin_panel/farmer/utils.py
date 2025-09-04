import pandas as pd
import json
from pathlib import Path
from django.conf import settings
from .models import HsnCode, Crop

CACHE_DIR = Path(settings.BASE_DIR) / "farmer" / "cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
CACHE_FILE = CACHE_DIR / "hsn_codes.json"

def import_hsn_from_excel_fileobj(file_obj):
    """
    file_obj: file-like (InMemoryUploadedFile or path)
    - Read Excel (expects columns HSN_CD, HSN_Description)
    - Update or create HsnCode rows
    - Dump JSON cache
    - Try auto-mapping crops -> hsn_code (best-effort)
    Returns dict with summary.
    """

    df = pd.read_excel(file_obj)

    # if your headers different logic
    rename_map = {}
    if "HSN_CD" in df.columns:
        rename_map["HSN_CD"] = "code"
    if "HSN_Description" in df.columns:
        rename_map["HSN_Description"] = "description"

    df = df.rename(columns=rename_map)

    created = 0
    updated = 0
    for _, row in df.iterrows():
        code = str(row.get("code", "")).strip()
        desc = str(row.get("description", "")).strip()
        if not code:
            continue
        obj, created_flag = HsnCode.objects.update_or_create(
            code=code,
            defaults={
                "name": desc[:150] if desc else code,
                "description": desc,
                "gst": 0,
                "active": True,
            }
        )
        if created_flag:
            created += 1
        else:
            updated += 1

    # Create JSON cache
    cache_data = list(HsnCode.objects.values("id", "code", "name", "description", "gst", "active"))
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache_data, f, indent=2, ensure_ascii=False)




























    # Auto-map crops -> hsn_code (best-effort)
    mapped = auto_map_crops_to_hsn()

    return {"created": created, "updated": updated, "cached_rows": len(cache_data), "auto_mapped": mapped, "cache_file": str(CACHE_FILE)}

def auto_map_crops_to_hsn():
    """
    Tries to link Crop.hsn_code by name/description matching.
    Returns number of crops mapped.
    """
    count = 0
    for crop in Crop.objects.filter(hsn_code__isnull=True):
        cname = crop.name.strip().lower()
        # 1) exact match on HsnCode.name
        h = HsnCode.objects.filter(name__iexact=crop.name).first()
        # 2) description contains crop name
        if not h:
            h = HsnCode.objects.filter(description__icontains=cname).first()
        # 3) name contains crop token
        if not h:
            h = HsnCode.objects.filter(name__icontains=cname).first()
        # 4) try token matching (split words)
        if not h:
            tokens = [t for t in cname.split() if len(t) > 2]
            for t in tokens:
                h = HsnCode.objects.filter(description__icontains=t).first()
                if h:
                    break

        if h:
            crop.hsn_code = h
            crop.save(update_fields=["hsn_code"])
            count += 1
    return count
