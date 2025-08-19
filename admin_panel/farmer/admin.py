from django.contrib import admin


from .models import (
    Farmer, FarmerAddress, FarmerLand,
    FarmerPestManagement, FarmerSeedManagement,
    FarmerFertilityManagement, FarmerSeasonCrop,FarmerInternalInspection,
    Season, Crop, State
)

admin.site.register(Farmer)
admin.site.register(FarmerAddress)
admin.site.register(FarmerLand)
admin.site.register(FarmerPestManagement)
admin.site.register(FarmerSeedManagement)
admin.site.register(FarmerFertilityManagement)
admin.site.register(FarmerSeasonCrop)
admin.site.register(FarmerInternalInspection)
admin.site.register(Season)
admin.site.register(Crop)
admin.site.register(State)
