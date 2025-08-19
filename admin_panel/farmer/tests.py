# from django.test import TestCase

# Create your tests here.
# ETL: parse the uploaded Excel into DataFrames ready for DB import
import pandas as pd, numpy as np, datetime, os
import json
from datetime import date, datetime
import pandas as pd


file_path = "G:/Test_admin_panel/admin_panel/farmer/excel/Copy of 340_DDD_Ahmedabad.xlsx"

def convert_dates(obj):
    if isinstance(obj, (pd.Timestamp, datetime, date)):
        return obj.isoformat()
    return obj

# Check if the file exists before attempting to read it
if not os.path.exists(file_path):
    print(f"Error: The file was not found at {file_path}")
    print("Please upload the file to your Colab environment or provide the correct path.")
else:
    df_raw = pd.read_excel(file_path, sheet_name="Sheet1", header=None)
    header = df_raw.iloc[7].tolist()
    data = df_raw.iloc[8:].reset_index(drop=True)

    # Helper: find header indices
    def find_index(cond):
        return next((i for i,h in enumerate(header) if isinstance(h,str) and cond.lower() in h.lower()), None)

    def find_all(cond):
        return [i for i,h in enumerate(header) if isinstance(h,str) and cond.lower() in h.lower()]

    # Identify key columns
    col_tracenet = find_index('tracenet code')
    col_unique_farmer = find_index('unique farmer code')
    col_first_name = find_index('farmer name')
    col_father_name = find_index("father's name")
    col_last_name = find_index('last name')
    col_aadhar = find_index('adhar card no') or find_index('aadhaar') or find_index('aadhar')
    col_village = find_index('village')
    col_mobile = find_index('mobile no')
    col_tehsil = find_index('tehsil') or find_index('taluka')
    col_district = find_index('district')
    col_state = find_index('state')
    col_pincode = find_index('pincode')
    col_total_area = find_index('total area')
    col_organic_area = find_index('actually organic area') or find_index('actually organic')
    col_last_forbidden = find_index('date of last use of forbidden')
    col_registration = find_index('date of registration')
    col_current_org_status = find_index('current organic status')

    # Crop and related columns
    col_crop_names = find_index('name of crop')
    area_cols = find_all('area (ha)')
    yield_cols = find_all('estimated yield')
    untreated_col = find_index('untreated') or find_index('untreated / treated')
    # Inputs columns (pairs)
    name_input_cols = find_all('name of inputs used')
    source_input_cols = find_all('source of inputs')

    # Inspections
    col_internal_inspection_date = find_index('date of internal inspection')
    col_internal_inspector = find_index('name of internal inspector')
    col_internal_inspector_mobile = find_index('mobile number')  # broad match - may capture other mobile columns
    col_internal_result = find_index('result of internal inspection')

    # Season from metadata row 4 (0-indexed)
    season_meta = df_raw.iloc[4,0] if pd.notna(df_raw.iloc[4,0]) else None

    # Prepare DataFrames
    farmers = []
    addresses = []
    lands = []
    season_crops = []
    seed_mgmt = []
    fertility = []
    pest = []
    inspections = []

    for idx in range(len(data)):
        row = data.iloc[idx]
        # Farmer basic
        tracenet_code = row[col_tracenet] if col_tracenet is not None else None
        unique_code = row[col_unique_farmer] if col_unique_farmer is not None else None
        first_name = row[col_first_name] if col_first_name is not None else None
        middle_name = row[col_father_name] if col_father_name is not None else None
        last_name = row[col_last_name] if col_last_name is not None else None
        aadhaar_card_number = row[col_aadhar] if col_aadhar is not None else None
        contact = row[col_mobile] if col_mobile is not None else None
        city = row[col_village] if col_village is not None else None
        tahsil = row[col_tehsil] if col_tehsil is not None else None
        district = row[col_district] if col_district is not None else None
        state = row[col_state] if col_state is not None else None
        pincode = row[col_pincode] if col_pincode is not None else None
        total_area = row[col_total_area] if col_total_area is not None else None
        organic_area = row[col_organic_area] if col_organic_area is not None else None
        last_use_of_forbidden_products_date = row[col_last_forbidden] if col_last_forbidden is not None else None
        registration_date = row[col_registration] if col_registration is not None else None
        current_organic_status = row[col_current_org_status] if col_current_org_status is not None else None
        
        
        farmer_id = idx + 1  # temporary id for linking in CSVs
        # Farmers table row
        farmers.append({
            'id': farmer_id,
            'first_name': first_name if pd.notna(first_name) else None,
            'middle_name': None,
            'last_name': last_name if pd.notna(last_name) else None,
            'contact': int(contact) if pd.notna(contact) and (str(contact).replace('.0','').isdigit()) else (str(contact) if pd.notna(contact) else None),
            'active': True,
            'fpo_id': None,
            'member_type': None,
            'emergency_no': None,
            'created_at': datetime.now(),
            'updated_at': datetime.now(),
            'deleted_at': None,
            'aadhaar_card_number': str(int(aadhaar_card_number)) if pd.notna(aadhaar_card_number) and (str(aadhaar_card_number).replace('.0','').isdigit()) else (str(aadhaar_card_number) if pd.notna(aadhaar_card_number) else None),
            'unique_no': str(unique_code) if pd.notna(unique_code) else None,
            'approved_by': None,
            'approved_at': None,
            'verify': None,
            'onboarding_step': None,
            'total_area': float(total_area) if pd.notna(total_area) else None,
            'organic_area': float(organic_area) if pd.notna(organic_area) else None,
            'last_use_of_forbidden_products_date': pd.to_datetime(last_use_of_forbidden_products_date).date() if pd.notna(last_use_of_forbidden_products_date) else None,
            'registration_date': pd.to_datetime(registration_date).date() if pd.notna(registration_date) else None,
            'unique_code': str(unique_code) if pd.notna(unique_code) else None,
            'tracenet_code': str(tracenet_code) if pd.notna(tracenet_code) else None,
            'document_type_id': None,
            'id_proof_number': None,
            'id_verified': None,
            'gender': None
        })

        # Address (one address per farmer: village -> city)
        addresses.append({
            'id': farmer_id,
            'addressable_type': 'Farmer',
            'addressable_id': farmer_id,
            'atype': 'permanent',
            'street': None,
            'landmark': None,
            'city': city if pd.notna(city) else None,
            'tahsil': tahsil if pd.notna(tahsil) else None,
            'district': district if pd.notna(district) else None,
            'state_id': state if pd.notna(state) else None,
            'country_id': None,
            'pincode': int(pincode) if pd.notna(pincode) and str(pincode).replace('.0','').isdigit() else (str(pincode) if pd.notna(pincode) else None),
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        })

        # Land: store total area as area_acres and ha
        area_ha = float(total_area) if pd.notna(total_area) else None
        area_acres = round(area_ha * 2.47105, 6) if area_ha is not None else None
        lands.append({
            'id': farmer_id,
            'farmer_id': farmer_id,
            'city': city if pd.notna(city) else None,
            'tahsil': tahsil if pd.notna(tahsil) else None,
            'district': district if pd.notna(district) else None,
            'state_id': state if pd.notna(state) else None,
            'survey_number': None,
            'area_acres': area_acres,
            'attachment': None,
            'created_at': datetime.now(),
            'updated_at': datetime.now(),
            'field_no': None,
            'latitude': None,
            'longitude': None,
            'current_organic_status': current_organic_status if pd.notna(current_organic_status) else None,
            'conversion': None
        })

        # Inspections - internal (if available)
        if col_internal_inspection_date is not None and pd.notna(row[col_internal_inspection_date]):
            inspections.append({
                'id': len(inspections)+1,
                'farmer_id': farmer_id,
                'date_of_internal_inspection': pd.to_datetime(row[col_internal_inspection_date]).date() if pd.notna(row[col_internal_inspection_date]) else None,
                'name_of_internal_inspection': row[col_internal_inspector] if col_internal_inspector is not None and pd.notna(row[col_internal_inspector]) else None,
                'result_of_internal_inspection': row[col_internal_result] if col_internal_result is not None and pd.notna(row[col_internal_result]) else None,
                'created_at': datetime.now(),
                'updated_at': datetime.now(),
                'contact_number': int(row[col_internal_inspector_mobile]) if col_internal_inspector_mobile is not None and pd.notna(row[col_internal_inspector_mobile]) and str(row[col_internal_inspector_mobile]).replace('.0','').isdigit() else (str(row[col_internal_inspector_mobile]) if col_internal_inspector_mobile is not None and pd.notna(row[col_internal_inspector_mobile]) else None),
                'inspection_id': None
            })

        # Parse crops: split crop names and pair with non-null area & yield values in sequence
        crop_names_raw = row[col_crop_names] if col_crop_names is not None else None
        crop_list = []
        if pd.notna(crop_names_raw):
            # split by comma and slash
            parts = [p.strip() for p in str(crop_names_raw).replace('/',',').split(',') if p.strip()!='']
            crop_list = parts

        # get non-null areas and yields in order of their column indices
        non_null_areas = [(i, row[i]) for i in area_cols if pd.notna(row[i])]
        non_null_yields = [(i, row[i]) for i in yield_cols if pd.notna(row[i])]

        # create crop_records by zipping crop_list with area/yield pairs
        max_records = max(len(crop_list), len(non_null_areas), len(non_null_yields))
        # We'll iterate by index and attempt to match: prefer crop_list order, else create records for area/yield pairs
        for j in range(max_records):
            crop_name = crop_list[j] if j < len(crop_list) else None
            area_val = non_null_areas[j][1] if j < len(non_null_areas) else (non_null_areas[j][1] if len(non_null_areas)>0 and j < len(non_null_areas) else None)
            yield_val = non_null_yields[j][1] if j < len(non_null_yields) else None
            season_crops.append({
                'id': len(season_crops)+1,
                'farmer_id': farmer_id,
                'season_id': season_meta if season_meta is not None else None,
                'crop_id': None,  # we can map crop_name to crops master later
                'crop_name': crop_name,
                'area': float(area_val) if pd.notna(area_val) else None,
                'estimated_yield': float(yield_val) if pd.notna(yield_val) else None,
                'dry_estimated_yield': None,
                'created_at': datetime.now(),
                'updated_at': datetime.now(),
                'harvest_yield': None,
                'sowing_date': None,
                'actual_harvest_date': None,
                'actual_dry_harvest_date': None,
                'hsn_code_id': None
            })

        # Seed management (treated_status)
        treated_status = row[untreated_col] if untreated_col is not None and pd.notna(row[untreated_col]) else None
        # Create one seed management record per crop in crop_list (if any)
        for crop_name in crop_list:
            seed_mgmt.append({
                'id': len(seed_mgmt)+1,
                'farmer_id': farmer_id,
                'crop_name': crop_name,
                'treated_status': treated_status if pd.notna(treated_status) else None,
                'created_at': datetime.now(),
                'updated_at': datetime.now()
            })

        # Inputs: for all name_input/source_input pairs, create fertility entries
        for ni_idx, si_idx in zip(name_input_cols, source_input_cols):
            if pd.notna(row[ni_idx]):
                fertility.append({
                    'id': len(fertility)+1,
                    'farmer_id': farmer_id,
                    'input_name': row[ni_idx],
                    'input_source': row[si_idx] if si_idx is not None and pd.notna(row[si_idx]) else None,
                    'created_at': datetime.now(),
                    'updated_at': datetime.now()
                })

        # Pest management: use the second pair of name/source inputs if present (heuristic)
        if len(name_input_cols) >= 2:
            ni_idx = name_input_cols[1]
            si_idx = source_input_cols[1] if len(source_input_cols) > 1 else None
            if pd.notna(row[ni_idx]):
                pest.append({
                    'id': len(pest)+1,
                    'farmer_id': farmer_id,
                    'input_name': row[ni_idx],
                    'input_source': row[si_idx] if si_idx is not None and pd.notna(row[si_idx]) else None,
                    'irrigation': row[27] if 27 < len(row) and pd.notna(row[27]) else None,
                    'created_at': datetime.now(),
                    'updated_at': datetime.now()
                })

    # Create DataFrames
    df_farmers = pd.DataFrame(farmers)
    df_addresses = pd.DataFrame(addresses)
    df_lands = pd.DataFrame(lands)
    df_season_crops = pd.DataFrame(season_crops)
    df_seed_mgmt = pd.DataFrame(seed_mgmt)
    df_fertility = pd.DataFrame(fertility)
    df_pest = pd.DataFrame(pest)
    df_inspections = pd.DataFrame(inspections)

    # Save to CSVs
    # out_dir = "/content/data/parsed_output"
    out_dir ="G:/Test_admin_panel/admin_panel/farmer/parsed_output"
    os.makedirs(out_dir, exist_ok=True)
    df_farmers.to_csv(os.path.join(out_dir, "farmers.csv"), index=False)
    df_addresses.to_csv(os.path.join(out_dir, "farmers_addresses.csv"), index=False)
    df_lands.to_csv(os.path.join(out_dir, "farmer_lands.csv"), index=False)
    df_season_crops.to_csv(os.path.join(out_dir, "farmer_season_crops.csv"), index=False)
    df_seed_mgmt.to_csv(os.path.join(out_dir, "farmer_seed_management.csv"), index=False)
    df_fertility.to_csv(os.path.join(out_dir, "farmer_fertility_management.csv"), index=False)
    df_pest.to_csv(os.path.join(out_dir, "farmer_pest_management.csv"), index=False)
    df_inspections.to_csv(os.path.join(out_dir, "farmer_internal_inspections.csv"), index=False)

    output_data = {
    "farmers": df_farmers.to_dict(orient="records"),
    "addresses": df_addresses.to_dict(orient="records"),
    "lands": df_lands.to_dict(orient="records"),
    "season_crops": df_season_crops.to_dict(orient="records"),
    "seed_management": df_seed_mgmt.to_dict(orient="records"),
    "fertility_management": df_fertility.to_dict(orient="records"),
    "pest_management": df_pest.to_dict(orient="records"),
    "internal_inspections": df_inspections.to_dict(orient="records")
    }
    
    out_dir = "parsed_output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "parsed_data.json"), "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2, default=convert_dates)

    print("✅ JSON file saved at:", os.path.join(out_dir, "parsed_data.json"))
