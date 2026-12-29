
from django.contrib import admin
from .models import DisasterReport


@admin.register(DisasterReport)
class DisasterReportAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'disaster_type',
        'reported_by',
        'priority',
        'status',
        'created_at',
    )

    list_filter = (
        'disaster_type',
        'priority',
        'status',
    )

    search_fields = (
        'title',
        'location',
        'description',
    )
