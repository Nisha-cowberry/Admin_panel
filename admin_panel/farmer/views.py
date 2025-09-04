
from django.shortcuts import render, redirect
from .forms import ExcelUploadForm
from .models import *
import pandas as pd
from django.contrib import messages
from datetime import date, datetime
from decimal import Decimal
from django.utils import timezone

from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.shortcuts import get_object_or_404
from django.db import transaction

def farmer_data(request):
    if request.method == "POST":
        form = ExcelUploadForm(request.POST, request.FILES)
        if form.is_valid():
            excel_file = request.FILES['file']

            # Read Excel
            df_raw = pd.read_excel(excel_file, header=None)
            header = df_raw.iloc[7].tolist()
            data = df_raw.iloc[8:].reset_index(drop=True)

            # Helper: find header indices
            def find_index(cond):
                return next((i for i,h in enumerate(header) if isinstance(h,str) and cond.lower() in h.lower()), None)

            def find_all(cond):
                return [i for i,h in enumerate(header) if isinstance(h,str) and cond.lower() in h.lower()]
           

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
            col_field_no = find_index('Field No / Khasara No.')
            col_latitude = find_index('Latitude (N)')
            col_longitude = find_index('Longitude(E)')


            # Crop and related columns
            col_crop_names = find_index('name of crop')
            col_season = find_index('kharif Season') or find_index('Kharif Season / Rabi Season / Zaid Season / Perennial Season')																										
            area_cols = find_all('area (ha)')
            yield_cols = find_all('estimated yield')
            untreated_col = find_index('untreated') or find_index('untreated / treated')
            col_fallow_land = find_index('Fallow land')
            col_actual_yield = find_index('Actual yield')

            # Inputs columns (pairs)
            name_input_cols = find_all('name of inputs used')
            source_input_cols = find_all('source of inputs')
            irrigation_cols = find_index('Rainfed') or find_index('Farm Irrigation Irigated/Rainfed')
           
            for idx in range(len(data)):
                row = data.iloc[idx]
                col_unique_farmer = (Decimal(row[col_unique_farmer])
                        if col_unique_farmer is not None and pd.notna(row[col_unique_farmer])
                        else Decimal('0.00'))

                farmer = Farmer.objects.create(
                    
                    tracenet_code = row[col_tracenet] if col_tracenet is not None else None,
                    unique_code = col_unique_farmer,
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
                    state_obj = State.objects.get(name=row[col_state])
                        
                                 
                FarmerAddress.objects.create(
                    farmer=farmer,
                    city=row[col_village] if col_village is not None else None,
                    tehsil=row[col_tehsil] if col_tehsil is not None else None,
                    district=row[col_district] if col_district is not None else None,
                    state=state_obj,
                    pincode=str(row[col_pincode]) if col_pincode is not None and pd.notna(row[col_pincode]) else None
                )

                area_ha = float(row[col_total_area]) if col_total_area is not None and pd.notna(row[col_total_area]) else None
                area_acres = round(area_ha * 2.47105, 6) if area_ha else None
                
                FarmerLand.objects.create(
                    farmer=farmer,
                    area_acres= area_acres,
                    field_no = row[col_field_no] if col_field_no is not None else None,
                    latitude = row[col_latitude] if col_latitude is not None else None,
                    longitude = row[col_longitude] if col_longitude is not None else None,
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
                
                    crop_obj = None
                    if crop_name:
                        crop_obj, _ = Crop.objects.get_or_create(name=crop_name)

                    season_obj = None
                    if col_season is not None and pd.notna(row[col_season]):
                        state_obj = Season.objects.get(name=row[col_season])

                    FarmerSeasonCrop.objects.create(
                        farmer=farmer,
                        season = season_obj,
                        crop = crop_obj,
                        area = area_val,
                        estimated_yield = yield_val,
                        # actual_yield = row[col_actual_yield] if col_actual_yield is not None else None,
                    )

                # Seed Management

                status_val = None
                if untreated_col is not None and pd.notna(str(row[untreated_col])):
                    raw_val = str(row[untreated_col]).strip().lower()
                    if raw_val in ["treated", "true", "yes", "1"]:
                        status_val = True
                    elif raw_val in ["untreated", "false", "no", "0"]:
                        status_val = False
                for crop_name in crop_list:

                 FarmerSeedManagement.objects.create(
                        farmer=farmer,
                        # crop_name = row[col_crop_names] if col_crop_names is not None else None,
                        crop_name = crop_name,
                        treated_status = status_val,
                        
                    )
                
                # Fertility Management
                for ni_idx, si_idx in zip(name_input_cols, source_input_cols):
                    if pd.notna(row[ni_idx]):
                        FarmerFertilityManagement.objects.create(
                            farmer=farmer,
                            input_name = str(row[ni_idx]) if ni_idx is not None else None,
                            input_source = str(row[si_idx]) if si_idx is not None else None,
                    )
                
                # Pest Management
                # if len(name_input_cols) >= 2:
                #     ni_idx = name_input_cols[1]
                #     si_idx = source_input_cols[1] if len(source_input_cols) > 1 else None
                if pd.notna(row[ni_idx]):
                        FarmerPestManagement.objects.create(
                            farmer=farmer,
                            input_name = str(row[ni_idx]) if ni_idx is not None else None,
                            input_source = str(row[si_idx]) if si_idx is not None else None,
                            irrigation = row[irrigation_cols] if irrigation_cols is not None else None,

                        )
                        fallow_land_val = (Decimal(str(row[col_fallow_land]))
                        if col_fallow_land is not None and pd.notna(row[col_fallow_land])
                        else Decimal('0.00'))  # fallback if empty

                        FpoFarmerSeasonFallowLand.objects.create(
                        farmer=farmer,
                        fallow_land = fallow_land_val,
                         )
            messages.success(request, "Data upload successfully.")
            return redirect('farmerdata')  # reload page or redirect to success
    else:
        form = ExcelUploadForm()

    return render(request, 'farmer/uploadfile.html', {'form': form})



## ADD HSN API


# def get_hsn_by_crop(request):
    crop_id = request.GET.get('crop_id')
    if not crop_id:
        return JsonResponse({"error": "Crop ID required"}, status=400)
    try:
        crop = Crop.objects.select_related('hsn_code').get(id=crop_id)
        if crop.hsn_code:
            return JsonResponse({
                "hsn_code_id": crop.hsn_code.id,
                "hsn_code": crop.hsn_code.code,
                "description": crop.hsn_code.description,
                "gst": str(crop.hsn_code.gst)
            })
        else:
            return JsonResponse({"hsn_code": None, "message": "No HSN code found"})
    except Crop.DoesNotExist:
        return JsonResponse({"error": "Invalid Crop ID"}, status=404)

    # if request.method == "POST":
    #     farmer = Farmer.objects.create(
    #         first_name=request.POST.get("farmer_name"),
    #         middle_name=request.POST.get("father_name"),  
    #         last_name=request.POST.get("last_name"),
    #         contact=request.POST.get("mobile"),
    #         aadhaar_card_number=request.POST.get("aadhaar"),
    #         unique_code=request.POST.get("unique_code"),
    #         tracenet_code=request.POST.get("tracenet_code"),
    #         gender=request.POST.get("gender", "").lower(),
    #         total_area=request.POST.get("total_area"),
    #         organic_area=request.POST.get("organic_area"),
    #         last_use_of_forbidden_products_date=request.POST.get("last_forbidden_date") or None,
    #         registration_date=request.POST.get("registration_date") or None,
    #     )

    #     # Address
    #     state = State.objects.filter(name=request.POST.get("state")).first()
    #     FarmerAddress.objects.create(
    #         farmer=farmer,
    #         atype="home",
    #         village=request.POST.get("village"),
    #         district=request.POST.get("district"),
    #         city=request.POST.get("city"),
    #         tehsil=request.POST.get("taluka"),
    #         pincode=request.POST.get("pincode"),
    #         state=state,
    #     )

    #     # Land
    #     FarmerLand.objects.create(
    #         farmer=farmer,
    #         survey_number=request.POST.get("survey_no"),
    #         field_no=request.POST.get("khasara_no"),
    #         latitude=request.POST.get("latitude"),
    #         longitude=request.POST.get("longitude"),
    #         current_organic_status=request.POST.get("organic_status"),
    #     )

    #     # Seed Management
    #     FarmerSeedManagement.objects.create(
    #         farmer=farmer,
    #         crop_name=request.POST.get("crop_name"),
    #         treated_status=True if request.POST.get("status") == "Treatead" else False
    #     )

    #     # Fertility
    #     FarmerFertilityManagement.objects.create(
    #         farmer=farmer,
    #         input_name=request.POST.get("fertility_input"),
    #         input_source=request.POST.get("fertility_source"),
    #     )

    #     # Pest Management
    #     FarmerPestManagement.objects.create(
    #         farmer=farmer,
    #         input_name=request.POST.get("pest_farm"),
    #         input_source=request.POST.get("pest_source"),
    #         irrigation=request.POST.get("irrigation"),
    #     )

    #     # Season Crop
    #     season = Season.objects.filter(name=request.POST.get("season[]")).first()
    #     crop = Crop.objects.filter(name=request.POST.get("crop_name")).first()
    #     hsn_id = request.POST.get('hsn_id')
    #     hsn = None
    #     if hsn_id:
    #         try:
    #              hsn = HsnCode.objects.get(pk=int(hsn_id))
    #         except (HsnCode.DoesNotExist, ValueError):
    #             hsn = None


    #     FarmerSeasonCrop.objects.create(
    #         farmer=farmer,
    #         season=season,
    #         crop=crop,
    #         hsn_code=hsn,
    #         area=request.POST.get("area"),
    #         sowing_date=request.POST.get("sowing_date") or None,
    #         actual_harvest_date=request.POST.get("harvest_date") or None,
    #         estimated_yield=request.POST.get("yield"),
    #     )

    #     # Internal Inspection
    #     inspection = Inspection.objects.filter(name=request.POST.get("inspection_type")).first()
    #     FarmerInternalInspection.objects.create(
    #         farmer=farmer,
    #         date_of_internal_inspection=request.POST.get("inspection_date") or None,
    #         name_of_internal_inspection=request.POST.get("inspector_name"),
    #         result_of_internal_inspection=request.POST.get("inspector_result"),
    #         inspection=inspection,
    #     )

    #     return redirect("farmerdetails")

    # crops = Crop.objects.all()
    # seasons = Season.objects.all()
    # inspections = Inspection.objects.all()
    # states = State.objects.all()
    # return render(request, "farmer/farmerdetails.html", {
    #     "crops": crops,
    #     "seasons": seasons,
    #     "inspections": inspections,
    #     "states": states,
    # })


# farmer details form #


# .......................upload hsncode ..............



#....... Main farmer form data store into database ............

def farmer_details(request):
    if request.method == "POST":
        # Farmer basic details
        farmer = Farmer.objects.create(
            first_name=request.POST.get("farmer_name"),
            middle_name=request.POST.get("father_name"),  
            last_name=request.POST.get("last_name"),
            contact=request.POST.get("mobile"),
            aadhaar_card_number=request.POST.get("aadhaar"),
            unique_code=request.POST.get("unique_code"),
            tracenet_code=request.POST.get("tracenet_code"),
            gender=request.POST.get("gender").lower(),
            total_area=request.POST.get("total_area"),
            organic_area=request.POST.get("organic_area"),
            last_use_of_forbidden_products_date=request.POST.get("last_forbidden_date"),
            registration_date=request.POST.get("registration_date"),
        )

        # Farmer Address
        state_name = request.POST.get("state")
        state = State.objects.filter(name=state_name).first()  

        FarmerAddress.objects.create(
            farmer=farmer,
            atype="home",
            village=request.POST.get("village"),
            district=request.POST.get("district"),
            city=request.POST.get("city"),  
            tehsil = request.POST.get("taluka"),
            pincode=request.POST.get("pincode"),
            state=state,
        )

        # Farmer Land details
        FarmerLand.objects.create(
            farmer=farmer,
            field_no = request.POST.get("khasara_no"),
            latitude = request.POST.get("latitude"),
            longitude = request.POST.get("longitude"),
            current_organic_status = request.POST.get("organic_status"),
            area_acres=request.POST.get("area_acres"),
        )

        # Seed Management
        FarmerSeedManagement.objects.create(
            farmer=farmer,
            crop_name=request.POST.get("crop_name"), 
            treated_status=True if request.POST.get("status") == "Treatead" else False
        )

        # Fertility Management
        FarmerFertilityManagement.objects.create(
                farmer=farmer,
                input_name=request.POST.get("fertility_input"),
                input_source=request.POST.get("fertility_source"),
            )

        # Pest Management
        FarmerPestManagement.objects.create(
                farmer=farmer,
                input_name=request.POST.get("pest_farm"),
                input_source=request.POST.get("pest_source"),
                irrigation=request.POST.get("irrigation"),
            )

        # Season Crop Details
        season_name = request.POST.get("season[]")
        season = Season.objects.filter(name=season_name).first()

        # crop_name = request.POST.get("crop_name")
        # crop = Crop.objects.filter(name=crop_name).first()
        crop_id = request.POST.get("crop_id")
        crop = Crop.objects.filter(id=crop_id).first()

        hsn_code_str = request.POST.get("hsn_code")
        hsn = HsnCode.objects.filter(code=hsn_code_str).first()
        
        FarmerSeasonCrop.objects.create(
            farmer=farmer,
            season=season,
            crop=crop,
            hsn_code=hsn,
            area=request.POST.get("area"),
            sowing_date=request.POST.get("sowing_date"),
            actual_harvest_date=request.POST.get("harvest_date"),
            estimated_yield=request.POST.get("yield"),
        )

        # Internal Inspection
      
        inspection_type_name = request.POST.get("inspection_type")
        inspection = Inspection.objects.filter(name=inspection_type_name).first()
        FarmerInternalInspection.objects.create(
                farmer=farmer,
                date_of_internal_inspection=request.POST.get("inspection_date"),
                name_of_internal_inspection=request.POST.get("inspector_name"),
                result_of_internal_inspection=request.POST.get("inspector_result"),
                inspection=inspection,
                # inspection = request.POST.get('inspection_type'),
            )

        return redirect("farmerdetails")

    crops = Crop.objects.all() 
    # state = State.objects.filter(active=True)
    return render(request, "farmer/farmerdetails.html",{'crops':crops})
