from django.db import models


class Country(models.Model):
    name = models.CharField(max_length=150)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class State(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    active = models.BooleanField(default=True)
    code = models.CharField(max_length=10, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.country.name})"


class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    state = models.ForeignKey(State, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Inspection(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class HsnCode(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    gst = models.DecimalField(max_digits=5, decimal_places=2)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

class Crop(models.Model):
    name = models.CharField(max_length=150)
    hsn_code = models.ForeignKey(HsnCode, on_delete=models.SET_NULL, blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Season(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class DocumentType(models.Model):
    name = models.CharField(max_length=150)
    active = models.BooleanField(default=True)
    applicable_for = models.CharField(max_length=100, blank=True, null=True)
    multiple_files = models.BooleanField(default=False)
    max_file_count = models.PositiveIntegerField(default=1)
    required_document = models.BooleanField(default=False)
    sample_attachment = models.FileField(upload_to="documents/samples/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name





class Farmer(models.Model):
    MEMBER_TYPES = [
        ("regular", "Regular"),
        ("associate", "Associate"),
    ]
    GENDERS = [
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other"),
    ]

    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    active = models.BooleanField(default=True)
    fpo_id = models.PositiveIntegerField(blank=True, null=True)  # Can later be ForeignKey
    member_type = models.CharField(max_length=20, choices=MEMBER_TYPES)
    emergency_no = models.CharField(max_length=15, blank=True, null=True)
    aadhaar_card_number = models.CharField(max_length=12, unique=True)
    unique_no = models.CharField(max_length=50, blank=True, null=True)
    approved_by = models.PositiveIntegerField(blank=True, null=True)
    approved_at = models.DateTimeField(blank=True, null=True)
    verify = models.BooleanField(default=False)
    onboarding_step = models.PositiveIntegerField(default=1)
    total_area = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    organic_area = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    last_use_of_forbidden_products_date = models.DateField(blank=True, null=True)
    registration_date = models.DateField(blank=True, null=True)
    unique_code = models.CharField(max_length=50, blank=True, null=True)
    tracenet_code = models.CharField(max_length=50, blank=True, null=True)
    document_type = models.ForeignKey(DocumentType, on_delete=models.SET_NULL, blank=True, null=True)
    id_proof_number = models.CharField(max_length=50, blank=True, null=True)
    id_verified = models.BooleanField(default=False)
    gender = models.CharField(max_length=10, choices=GENDERS, blank=True, null=True)
    tracnet_date_of_registration = models.DateField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class FarmerAddress(models.Model):
    ADDRESS_TYPES = [
        ("home", "Home"),
        ("office", "Office"),
        ("other", "Other"),
    ]
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    atype = models.CharField(max_length=20, choices=ADDRESS_TYPES)
    street = models.CharField(max_length=200)
    landmark = models.CharField(max_length=200, blank=True, null=True)
    village = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100)
    tehsil = models.CharField(max_length=100, blank=True, null=True)
    district = models.CharField(max_length=100)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True)
    pincode = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FarmerFertilityManagement(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    input_name = models.CharField(max_length=150)
    input_source = models.CharField(max_length=150, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FarmerInternalInspection(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    date_of_internal_inspection = models.DateField()
    name_of_internal_inspection = models.CharField(max_length=150)
    result_of_internal_inspection = models.TextField(blank=True, null=True)
    contact_number = models.CharField(max_length=15, blank=True, null=True)
    inspection = models.ForeignKey(Inspection, on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FarmerLand(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    city = models.CharField(max_length=100)
    tahsil = models.CharField(max_length=100, blank=True, null=True)
    district = models.CharField(max_length=100)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, blank=True, null=True)
    survey_number = models.CharField(max_length=100)
    area_acres = models.DecimalField(max_digits=10, decimal_places=2)
    attachment = models.FileField(upload_to="lands/", blank=True, null=True)
    field_no = models.CharField(max_length=50, blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    current_organic_status = models.CharField(max_length=100, blank=True, null=True)
    conversion = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FarmerPestManagement(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    input_name = models.CharField(max_length=150)
    input_source = models.CharField(max_length=150, blank=True, null=True)
    irrigation = models.CharField(max_length=150, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FarmerSeasonCrop(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    season = models.ForeignKey(Season, on_delete=models.SET_NULL, blank=True, null=True)
    crop = models.ForeignKey(Crop, on_delete=models.SET_NULL, blank=True, null=True)
    area = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    estimated_yield = models.DecimalField(max_digits=10, decimal_places=2 ,null=True, blank=True)
    dry_estimated_yield = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    harvest_yield = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    sowing_date = models.DateField(blank=True, null=True)
    actual_harvest_date = models.DateField(blank=True, null=True)
    actual_dry_harvest_date = models.DateField(blank=True, null=True)
    hsn_code = models.ForeignKey(HsnCode, on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    actual_yield = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)


class FarmerSeedManagement(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    crop_name = models.CharField(max_length=150)
    treated_status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class FpoFarmerSeasonFallowLand(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    season = models.ForeignKey(Season, on_delete=models.SET_NULL, blank=True, null=True)
    fallow_land = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


