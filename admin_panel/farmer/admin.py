from django.contrib import admin


from .models import (
    Farmer, FarmerAddress, FarmerLand,
    FarmerPestManagement, FarmerSeedManagement,
    FarmerFertilityManagement, FarmerSeasonCrop,FarmerInternalInspection,FpoFarmerSeasonFallowLand,
    Season, Crop, State, Country, City, HsnCode, Inspection,
)

class FarmerAddressInline(admin.StackedInline):
    model= FarmerAddress
    extra = 0

class FarmerLandInline(admin.StackedInline):
    model = FarmerLand
    extra = 0
class FarmerSeasonCropInline(admin.StackedInline):
    model = FarmerSeasonCrop
    extra = 0
    
class FpoFarmerSeasonFallowLandInline(admin.StackedInline):
    model = FpoFarmerSeasonFallowLand
    extra = 0
    
class FarmerSeedManagementInline(admin.StackedInline):
    model = FarmerSeedManagement
    extra = 0
    
class FarmerPestManagementInline(admin.StackedInline):
    model = FarmerPestManagement
    extra = 0
    
class FarmerFertilityManagementInline(admin.StackedInline):
    model = FarmerFertilityManagement
    extra = 0

class FpoFarmerSeasonFallowLandInline(admin.StackedInline):
    model = FpoFarmerSeasonFallowLand
    extra = 0
    
class FarmerInternal_InspectionInline(admin.StackedInline):
    model = FarmerInternalInspection
    extra = 0
    


class FarmerAdmin(admin.ModelAdmin):
    inlines =[FarmerAddressInline,FarmerLandInline,FarmerSeasonCropInline,
    FarmerSeedManagementInline,FarmerFertilityManagementInline,FarmerPestManagementInline,
    FpoFarmerSeasonFallowLandInline,FarmerInternal_InspectionInline]




admin.site.register(Farmer,FarmerAdmin)
# admin.site.register(FarmerAddress)
# admin.site.register(FarmerLand)
# admin.site.register(FarmerPestManagement)
# admin.site.register(FarmerSeedManagement)
# admin.site.register(FarmerFertilityManagement)
# admin.site.register(FarmerSeasonCrop)
# admin.site.register(FarmerInternalInspection)
# admin.site.register(FpoFarmerSeasonFallowLand)
admin.site.register(Season)
admin.site.register(Crop)
admin.site.register(State)
admin.site.register(Country)
admin.site.register(City)
admin.site.register(HsnCode)
admin.site.register(Inspection)

