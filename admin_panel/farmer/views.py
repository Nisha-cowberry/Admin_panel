
# from django.shortcuts import render, redirect
# from .models import (
#     Farmer, FarmerAddress, FarmerLand,
#     FarmerPestManagement, FarmerSeedManagement,
#     FarmerFertilityManagement, FarmerSeasonCrop
# )
# import pandas as pd
# from django.contrib import messages
# from decimal import Decimal, InvalidOperation
# from datetime import datetime

# def parse_decimal(value):
#     """Convert value to Decimal safely."""
#     try:
#         if pd.isna(value):
#             return None
#         return Decimal(str(value))
#     except (InvalidOperation, TypeError, ValueError):
#         return None


# def parse_date(value):
#     """Convert Excel value to datetime.date safely."""
#     if pd.isna(value):
#         return None
#     if isinstance(value, datetime):
#         return value.date()
#     try:
#         return datetime.strptime(str(value), "%d-%m-%Y").date()
#     except (ValueError, TypeError):
#         return None

# def parse_boolean(value):       # """Convert Excel value to Python boolean safely."""
   
#     if pd.isna(value):
#         return None
#     if isinstance(value, bool):
#         return value
#     value_str = str(value).strip().lower()
#     if value_str in ['yes', 'true', '1']:
#         return True
#     elif value_str in ['no', 'false', '0']:
#         return False
#     else:
#         return None  # invalid or empty value

# def farmer_data(request):
#     if request.method == "POST":
#         if "file" not in request.FILES:
#             print("No file uploaded")
#             messages.error(request, "No file uploaded!!")
#             return redirect("/farmerdata")  

#         file = request.FILES['file']

#         try:
#             df = pd.read_excel(file) 
#             print(f"File loaded successfully with {len(df)} rows")

#             for index, row in df.iterrows():
#                 if index < 2:
#                     continue
#                 # Debug print: see data in CMD
#                 print(f"\n--- Processing row {index+1} ---")
#                 print(row.to_dict())
            
#                 def parse_decimal(value):
#                     """Convert Excel value to Decimal safely."""
#                     try:
#                         return Decimal(str(value))
#                     except (InvalidOperation, TypeError, ValueError):
#                         return None

#                 total_area = parse_decimal(row.get("Total Area (Ha.)"))
#                 organic_area = parse_decimal(row.get("Actually Organic Area (HA.)"))
#                 last_use_date = parse_date(row.get("Date of last use of forbidden products"))
#                 registration_date = parse_date(row.get("Date of registration"))

#                 farmer, _ = Farmer.objects.update_or_create(
#                     unique_no=row.get("Unique Farmer Code") or "",
#                     defaults={
#                         "tracenet_code": row.get("Tracenet Code") or "",
#                         "first_name": row.get("Farmer Name") or "",
#                         "middle_name": row.get("Father's Name") or "",
#                         "last_name": row.get("Last Name") or "",
#                         "aadhaar_card_number": row.get("Adhar Card No") or "",
#                         "total_area": total_area or 0,
#                         "organic_area": organic_area or 0,
#                         "last_use_of_forbidden_products_date": last_use_date,
#                         "registration_date": registration_date,
#                         "contact": row.get("Mobile no") or "",
#                     }
#                 )
#                 print(f"Farmer saved: {farmer.unique_no}")
#                 farmer.save()
                
#                 state_name = row.get('State')
#                 if state_name: 
#                     state_obj, _ = State.objects.get_or_create(name=state_name)
#                 else:  
#                     state_obj = None

#                 FarmerAddress.objects.create(
#                     farmer=farmer,
#                     village=row.get('village') or "",
#                     tehsil=row.get('tehsil') or "",
#                     district=row.get('District') or "",
#                     state=state_obj,  
#                     pincode=row.get('Pincode') or ""
#                 )
#                 print("farmerAddress")

#                 latitude = parse_decimal(row.get("latitude"))
#                 longitude = parse_decimal(row.get("longitude"))

#                 FarmerLand.objects.create(
#                     farmer=farmer,
#                     field_no=row.get('Field No/ Khasara No') or "",
#                     latitude=latitude,
#                     longitude=longitude,
#                     current_organic_status=row.get("current organic status") or "",
#                     area_acres=0,
#                 )
#                 print("FarmerLand saved")

#                 treated_status = parse_boolean(row.get('Treated/untreated'))
#                 if treated_status is None:
#                     treated_status = False
#                 irrigation = parse_boolean(row.get('Irrigation'))

#                 FarmerSeedManagement.objects.create(
#                     farmer=farmer,
#                     crop_name=row.get('Crop name') or "",
#                     treated_status=treated_status,
#                 )
#                 print("FarmerSeedManagement saved")

#                 FarmerPestManagement.objects.create(
#                     farmer=farmer,
#                     input_name=row.get('Name of input') or "",
#                     input_source=row.get('Input Source') or "",
#                     irrigation=irrigation,
#                 )
#                 print("FarmerPestManagement saved")

                
#                 FarmerFertilityManagement.objects.create(
#                     farmer=farmer,
#                     input_name=row.get('Input Name') or "",
#                     input_source=row.get('Input source') or "",
#                 )
#                 print("FarmerFertilityManagement saved")

#                 area = parse_decimal(row.get('Area')) or Decimal('0')
#                 estimated_yield = parse_decimal(row.get('Estimated Yield (MT)')) or Decimal('0')

#                 season_name = row.get('Season')
#                 if season_name:
#                     season_obj, _ = Season.objects.get_or_create(name=season_name)
#                 else:
#                     season_obj = None  

#                 crop_name = row.get('Crop')
#                 if crop_name:
#                     crop_obj, _ = Crop.objects.get_or_create(name=crop_name)
#                 else:
#                     crop_obj = None  

#                 FarmerSeasonCrop.objects.create(
#                     farmer=farmer,
#                     season=season_obj,
#                     crop=crop_obj,
#                     area=area,
#                     estimated_yield= estimated_yield,
#                 )
#                 print("FarmerSeasonCrop saved")

#             print("\nAll rows processed successfully!")
#             messages.success(request, "Data imported successfully!")
#             return redirect("farmerdata")

#         except Exception as e:
#             print(f"Error processing file: {e}")
#             messages.error(request, f"Error processing file: {e}")
#             return redirect("farmerdata")

#     return render(request, "farmer/uploadfile.html")






# # from django.test import TestCase

# # Create your tests here.
# # ETL: parse the uploaded Excel into DataFrames ready for DB import

# import pandas as pd, numpy as np, datetime, os
# import json
# from datetime import date, datetime
# import pandas as pd
# from .models import *
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt


# @csrf_exempt
# def farmer_data(request):
#     if request.method != "POST":
#         return JsonResponse({"error": "Only POST method allowed"}, status=400)

#     # Check if a file is uploaded
#     excel_file = request.FILES.get("file")
#     if not excel_file:
#         return JsonResponse({"error": "No file uploaded"}, status=400)

#     try:
#         # Read the Excel file
#         df_raw = pd.read_excel(excel_file, sheet_name="Sheet1", header=None)

#         # Extract header (row 8) and data (from row 9 onwards)
#         header = df_raw.iloc[7].tolist()
#         df_data = df_raw.iloc[8:].reset_index(drop=True)
#         df_data.columns = header

#         # Helper: find header indices
#         def find_index(cond):
#             return next((i for i,h in enumerate(header) if isinstance(h,str) and cond.lower() in h.lower()), None)

#         def find_all(cond):
#             return [i for i,h in enumerate(header) if isinstance(h,str) and cond.lower() in h.lower()]

#         # Identify key columns
#         col_tracenet = find_index('tracenet code')
#         col_unique_farmer = find_index('unique farmer code')
#         col_first_name = find_index('farmer name')
#         col_father_name = find_index("father's name")
#         col_last_name = find_index('last name')
#         col_aadhar = find_index('adhar card no') or find_index('aadhaar') or find_index('aadhar')
#         col_village = find_index('village')
#         col_mobile = find_index('mobile no')
#         col_tehsil = find_index('tehsil') or find_index('taluka')
#         col_district = find_index('district')
#         col_state = find_index('state')
#         col_pincode = find_index('pincode')
#         col_total_area = find_index('total area')
#         col_organic_area = find_index('actually organic area') or find_index('actually organic')
#         col_last_forbidden = find_index('date of last use of forbidden')
#         col_registration = find_index('date of registration')
#         col_current_org_status = find_index('current organic status')

#         # Crop and related columns
#         col_crop_names = find_index('name of crop')
#         area_cols = find_all('area (ha)')
#         yield_cols = find_all('estimated yield')
#         untreated_col = find_index('untreated') or find_index('untreated / treated')
#         # Inputs columns (pairs)
#         name_input_cols = find_all('name of inputs used')
#         source_input_cols = find_all('source of inputs')

#         # Inspections
#         col_internal_inspection_date = find_index('date of internal inspection')
#         col_internal_inspector = find_index('name of internal inspector')
#         col_internal_inspector_mobile = find_index('mobile number')  # broad match - may capture other mobile columns
#         col_internal_result = find_index('result of internal inspection')

#         # Season from metadata row 4 (0-indexed)
#         season_meta = df_raw.iloc[4,0] if pd.notna(df_raw.iloc[4,0]) else None

#         # Prepare DataFrames
#         farmers = []
#         addresses = []
#         lands = []
#         season_crops = []
#         seed_mgmt = []
#         fertility = []
#         pest = []
#         inspections = []

#         for idx in range(len(data)):
#             row = data.iloc[idx]
#             # Farmer basic
#             tracenet_code = row[col_tracenet] if col_tracenet is not None else None
#             unique_code = row[col_unique_farmer] if col_unique_farmer is not None else None
#             first_name = row[col_first_name] if col_first_name is not None else None
#             middle_name = row[col_father_name] if col_father_name is not None else None
#             last_name = row[col_last_name] if col_last_name is not None else None
#             aadhaar_card_number = row[col_aadhar] if col_aadhar is not None else None
#             contact = row[col_mobile] if col_mobile is not None else None
#             village = row[col_village] if col_village is not None else None
#             tehsil = row[col_tehsil] if col_tehsil is not None else None
#             district = row[col_district] if col_district is not None else None
#             state = row[col_state] if col_state is not None else None
#             pincode = row[col_pincode] if col_pincode is not None else None
#             total_area = row[col_total_area] if col_total_area is not None else None
#             organic_area = row[col_organic_area] if col_organic_area is not None else None
#             last_use_of_forbidden_products_date = row[col_last_forbidden] if col_last_forbidden is not None else None
#             registration_date = row[col_registration] if col_registration is not None else None
#             current_organic_status = row[col_current_org_status] if col_current_org_status is not None else None

#         farmer_id = idx + 1  # temporary id for linking in CSVs
#         # Farmers table row
#         farmers.append({
#             'id': farmer_id,
#             'first_name': first_name if pd.notna(first_name) else None,
#             'middle_name': None,
#             'last_name': last_name if pd.notna(last_name) else None,
#             'contact': int(mobile) if pd.notna(mobile) and (str(mobile).replace('.0','').isdigit()) else (str(mobile) if pd.notna(mobile) else None),
#             'active': True,
#             'fpo_id': None,
#             'member_type': None,
#             'emergency_no': None,
#             'created_at': datetime.now(),
#             'updated_at': datetime.now(),
#             'deleted_at': None,
#             'aadhaar_card_number': str(int(aadhar)) if pd.notna(aadhar) and (str(aadhar).replace('.0','').isdigit()) else (str(aadhar) if pd.notna(aadhar) else None),
#             'unique_no': str(unique_farmer) if pd.notna(unique_farmer) else None,
#             'approved_by': None,
#             'approved_at': None,
#             'verify': None,
#             'onboarding_step': None,
#             'total_area': float(total_area) if pd.notna(total_area) else None,
#             'organic_area': float(organic_area) if pd.notna(organic_area) else None,
#             'last_use_of_forbidden_products_date': pd.to_datetime(last_forbidden).date() if pd.notna(last_forbidden) else None,
#             'registration_date': pd.to_datetime(registration_date).date() if pd.notna(registration_date) else None,
#             'unique_code': str(unique_farmer) if pd.notna(unique_farmer) else None,
#             'tracenet_code': str(tracenet) if pd.notna(tracenet) else None,
#             'document_type_id': None,
#             'id_proof_number': None,
#             'id_verified': None,
#             'gender': None
#         })

#         # Address (one address per farmer: village -> city)
#         addresses.append({
#             'id': farmer_id,
#             'addressable_type': 'Farmer',
#             'addressable_id': farmer_id,
#             'atype': 'permanent',
#             'street': None,
#             'landmark': None,
#             'city': village if pd.notna(village) else None,
#             'tehsil': tehsil if pd.notna(tehsil) else None,
#             'district': district if pd.notna(district) else None,
#             'state_id': state if pd.notna(state) else None,
#             'country_id': None,
#             'pincode': int(pincode) if pd.notna(pincode) and str(pincode).replace('.0','').isdigit() else (str(pincode) if pd.notna(pincode) else None),
#             'created_at': datetime.now(),
#             'updated_at': datetime.now()
#         })

#         # Land: store total area as area_acres and ha
#         area_ha = float(total_area) if pd.notna(total_area) else None
#         area_acres = round(area_ha * 2.47105, 6) if area_ha is not None else None
#         lands.append({
#             'id': farmer_id,
#             'farmer_id': farmer_id,
#             'city': village if pd.notna(village) else None,
#             'tahsil': tehsil if pd.notna(tehsil) else None,
#             'district': district if pd.notna(district) else None,
#             'state_id': state if pd.notna(state) else None,
#             'survey_number': None,
#             'area_acres': area_acres,
#             'attachment': None,
#             'created_at': datetime.now(),
#             'updated_at': datetime.now(),
#             'field_no': None,
#             'latitude': None,
#             'longitude': None,
#             'current_organic_status': current_org_status if pd.notna(current_org_status) else None,
#             'conversion': None
#         })

#         # Inspections - internal (if available)
#         if col_internal_inspection_date is not None and pd.notna(row[col_internal_inspection_date]):
#             inspections.append({
#                 'id': len(inspections)+1,
#                 'farmer_id': farmer_id,
#                 'date_of_internal_inspection': pd.to_datetime(row[col_internal_inspection_date]).date() if pd.notna(row[col_internal_inspection_date]) else None,
#                 'name_of_internal_inspection': row[col_internal_inspector] if col_internal_inspector is not None and pd.notna(row[col_internal_inspector]) else None,
#                 'result_of_internal_inspection': row[col_internal_result] if col_internal_result is not None and pd.notna(row[col_internal_result]) else None,
#                 'created_at': datetime.now(),
#                 'updated_at': datetime.now(),
#                 'contact_number': int(row[col_internal_inspector_mobile]) if col_internal_inspector_mobile is not None and pd.notna(row[col_internal_inspector_mobile]) and str(row[col_internal_inspector_mobile]).replace('.0','').isdigit() else (str(row[col_internal_inspector_mobile]) if col_internal_inspector_mobile is not None and pd.notna(row[col_internal_inspector_mobile]) else None),
#                 'inspection_id': None
#             })

#         # Parse crops: split crop names and pair with non-null area & yield values in sequence
#         crop_names_raw = row[col_crop_names] if col_crop_names is not None else None
#         crop_list = []
#         if pd.notna(crop_names_raw):
#             # split by comma and slash
#             parts = [p.strip() for p in str(crop_names_raw).replace('/',',').split(',') if p.strip()!='']
#             crop_list = parts

#         # get non-null areas and yields in order of their column indices
#         non_null_areas = [(i, row[i]) for i in area_cols if pd.notna(row[i])]
#         non_null_yields = [(i, row[i]) for i in yield_cols if pd.notna(row[i])]

#         # create crop_records by zipping crop_list with area/yield pairs
#         max_records = max(len(crop_list), len(non_null_areas), len(non_null_yields))
#         # We'll iterate by index and attempt to match: prefer crop_list order, else create records for area/yield pairs
#         for j in range(max_records):
#             crop_name = crop_list[j] if j < len(crop_list) else None
#             area_val = non_null_areas[j][1] if j < len(non_null_areas) else (non_null_areas[j][1] if len(non_null_areas)>0 and j < len(non_null_areas) else None)
#             yield_val = non_null_yields[j][1] if j < len(non_null_yields) else None
#             season_crops.append({
#                 'id': len(season_crops)+1,
#                 'farmer_id': farmer_id,
#                 'season_id': season_meta if season_meta is not None else None,
#                 'crop_id': None,  # we can map crop_name to crops master later
#                 'crop_name': crop_name,
#                 'area': float(area_val) if pd.notna(area_val) else None,
#                 'estimated_yield': float(yield_val) if pd.notna(yield_val) else None,
#                 'dry_estimated_yield': None,
#                 'created_at': datetime.now(),
#                 'updated_at': datetime.now(),
#                 'harvest_yield': None,
#                 'sowing_date': None,
#                 'actual_harvest_date': None,
#                 'actual_dry_harvest_date': None,
#                 'hsn_code_id': None
#             })

#         # Seed management (treated_status)
#         treated_status = row[untreated_col] if untreated_col is not None and pd.notna(row[untreated_col]) else None
#         # Create one seed management record per crop in crop_list (if any)
#         for crop_name in crop_list:
#             seed_mgmt.append({
#                 'id': len(seed_mgmt)+1,
#                 'farmer_id': farmer_id,
#                 'crop_name': crop_name,
#                 'treated_status': treated_status if pd.notna(treated_status) else None,
#                 'created_at': datetime.now(),
#                 'updated_at': datetime.now()
#             })

#         # Inputs: for all name_input/source_input pairs, create fertility entries
#         for ni_idx, si_idx in zip(name_input_cols, source_input_cols):
#             if pd.notna(row[ni_idx]):
#                 fertility.append({
#                     'id': len(fertility)+1,
#                     'farmer_id': farmer_id,
#                     'input_name': row[ni_idx],
#                     'input_source': row[si_idx] if si_idx is not None and pd.notna(row[si_idx]) else None,
#                     'created_at': datetime.now(),
#                     'updated_at': datetime.now()
#                 })

#         # Pest management: use the second pair of name/source inputs if present (heuristic)
#         if len(name_input_cols) >= 2:
#             ni_idx = name_input_cols[1]
#             si_idx = source_input_cols[1] if len(source_input_cols) > 1 else None
#             if pd.notna(row[ni_idx]):
#                 pest.append({
#                     'id': len(pest)+1,
#                     'farmer_id': farmer_id,
#                     'input_name': row[ni_idx],
#                     'input_source': row[si_idx] if si_idx is not None and pd.notna(row[si_idx]) else None,
#                     'irrigation': row[27] if 27 < len(row) and pd.notna(row[27]) else None,
#                     'created_at': datetime.now(),
#                     'updated_at': datetime.now()
#                 })

#         # Create DataFrames
#         df_farmers = pd.DataFrame(farmers)
#         df_addresses = pd.DataFrame(addresses)
#         df_lands = pd.DataFrame(lands)
#         df_season_crops = pd.DataFrame(season_crops)
#         df_seed_mgmt = pd.DataFrame(seed_mgmt)
#         df_fertility = pd.DataFrame(fertility)
#         df_pest = pd.DataFrame(pest)
#         df_inspections = pd.DataFrame(inspections)

#         # Save to CSVs
#         out_dir = "/content/data/parsed_output"
#         os.makedirs(out_dir, exist_ok=True)
#         df_farmers.to_csv(os.path.join(out_dir, "farmers.csv"), index=False)
#         df_addresses.to_csv(os.path.join(out_dir, "farmers_addresses.csv"), index=False)
#         df_lands.to_csv(os.path.join(out_dir, "farmer_lands.csv"), index=False)
#         df_season_crops.to_csv(os.path.join(out_dir, "farmer_season_crops.csv"), index=False)
#         df_seed_mgmt.to_csv(os.path.join(out_dir, "farmer_seed_management.csv"), index=False)
#         df_fertility.to_csv(os.path.join(out_dir, "farmer_fertility_management.csv"), index=False)
#         df_pest.to_csv(os.path.join(out_dir, "farmer_pest_management.csv"), index=False)
#         df_inspections.to_csv(os.path.join(out_dir, "farmer_internal_inspections.csv"), index=False)

#         output_data = {
#         "farmers": df_farmers.to_dict(orient="records"),
#         "addresses": df_addresses.to_dict(orient="records"),
#         "lands": df_lands.to_dict(orient="records"),
#         "season_crops": df_season_crops.to_dict(orient="records"),
#         "seed_management": df_seed_mgmt.to_dict(orient="records"),
#         "fertility_management": df_fertility.to_dict(orient="records"),
#         "pest_management": df_pest.to_dict(orient="records"),
#         "internal_inspections": df_inspections.to_dict(orient="records")
#         }
    
#         out_dir = "parsed_output"
#         os.makedirs(out_dir, exist_ok=True)
#         with open(os.path.join(out_dir, "parsed_data.json"), "w", encoding="utf-8") as f:
#             json.dump(output_data, f, ensure_ascii=False, indent=2, default=convert_dates)

#         print("✅ JSON file saved at:", os.path.join(out_dir, "parsed_data.json"))

#  # Return success response with file paths
#         return JsonResponse({
#             "message": "File processed successfully",
#             "farmers_csv": farmers_csv,
#             "addresses_csv": addresses_csv,
#             "lands_csv": lands_csv
#         })

#     except Exception as e:
#         return JsonResponse({"error": str(e)}, status=500)






# farmers/views.py

from django.shortcuts import render, redirect
from .forms import ExcelUploadForm
from .models import *
import pandas as pd

def farmer_data(request):
    if request.method == "POST":
        form = ExcelUploadForm(request.POST, request.FILES)
        if form.is_valid():
            excel_file = request.FILES['file']

            # Read Excel
            df_raw = pd.read_excel(excel_file, header=None)
            header = df_raw.iloc[7].tolist()
            data = df_raw.iloc[8:].reset_index(drop=True)

            def find_index(cond):
                return next((i for i,h in enumerate(header) if isinstance(h,str) and cond.lower() in h.lower()), None)

            # Map columns (same as admin example)
            col_first_name = find_index('farmer name')
            col_father_name = find_index("father's name")
            col_last_name = find_index('last name')
            col_mobile = find_index('mobile no')
            col_aadhar = find_index('adhar card no')
            col_unique_farmer = find_index('unique farmer code')
            col_total_area = find_index('total area')
            col_organic_area = find_index('actually organic area')
            col_last_forbidden = find_index('date of last use of forbidden')
            col_registration = find_index('date of registration')
            col_tracenet = find_index('tracenet code')
            col_current_org_status = find_index('current organic status')
            col_village = find_index('village')
            col_tehsil = find_index('tehsil')
            col_district = find_index('district')
            col_state = find_index('state')
            col_pincode = find_index('pincode')
            col_internal_inspection_date = find_index('date of internal inspection')
            col_internal_inspector = find_index('name of internal inspector')
            col_internal_result = find_index('result of internal inspection')
            col_internal_inspector_mobile = find_index('mobile number')
            col_trancent_date_reg = find_index('tracnet Date of registration')

            for idx in range(len(data)):
                row = data.iloc[idx]
                farmer = Farmer.objects.create(
                    
                    # current_organic_status = row[col_current_org_status] if col_current_org_status is not None else None
                    tracenet_code = row[col_tracenet] if col_tracenet is not None else None,
                    unique_code = row[col_unique_farmer] if col_unique_farmer is not None else None,
                    first_name = row[col_first_name] if col_first_name is not None else None,
                    middle_name = row[col_father_name] if col_father_name is not None else None,
                    last_name = row[col_last_name] if col_last_name is not None else None,
                    aadhaar_card_number = row[col_aadhar] if col_aadhar is not None else None,
                    contact = row[col_mobile] if col_mobile is not None else None,
                    total_area = row[col_total_area] if col_total_area is not None else None,
                    organic_area = row[col_organic_area] if col_organic_area is not None else None,
                    last_use_of_forbidden_products_date = row[col_last_forbidden] if col_last_forbidden is not None else None,
                    registration_date = row[col_registration] if col_registration is not None else None,
                    tracnet_date_of_registration = row[col_trancent_date_reg] if col_trancent_date_reg is not None else None

                )
                
                state_obj = None
                if col_state is not None and pd.notna(row[col_state]):
                    state_obj = State.objects.filter(name=row[col_state]).first()
                    
                FarmerAddress.objects.create(
                    farmer=farmer,
                    city=row[col_village] if col_village is not None else None,
                    tehsil=row[col_tehsil] if col_tehsil is not None else None,
                    district=row[col_district] if col_district is not None else None,
                    # state_id=row[col_state] if col_state is not None else None,
                    state=state_obj,
                    pincode=str(row[col_pincode]) if col_pincode is not None and pd.notna(row[col_pincode]) else None
                )

                area_ha = float(row[col_total_area]) if col_total_area is not None and pd.notna(row[col_total_area]) else None
                area_acres = round(area_ha * 2.47105, 6) if area_ha else None
                
                FarmerLand.objects.create(
                    farmer=farmer,
                    area_acres=area_acres,
                    city=row[col_village] if col_village is not None else None,
                    tahsil=row[col_tehsil] if col_tehsil is not None else None,
                    district=row[col_district] if col_district is not None else None,
                    state=state_obj,
                    current_organic_status = row[col_current_org_status] if col_current_org_status is not None else None
                )

                if col_internal_inspection_date is not None and pd.notna(row[col_internal_inspection_date]):
                    FarmerInternalInspection.objects.create(
                        farmer=farmer,
                        date_of_internal_inspection=pd.to_datetime(row[col_internal_inspection_date]).date(),
                        name_of_internal_inspection=row[col_internal_inspector] if col_internal_inspector is not None else None,
                        result_of_internal_inspection=row[col_internal_result] if col_internal_result is not None else None,
                        contact_number=str(row[col_internal_inspector_mobile]) if col_internal_inspector_mobile is not None and pd.notna(row[col_internal_inspector_mobile]) else None
                    )

            return redirect('uploadfile')  # reload page or redirect to success
    else:
        form = ExcelUploadForm()
    return render(request, 'farmer/uploadfile.html', {'form': form})
