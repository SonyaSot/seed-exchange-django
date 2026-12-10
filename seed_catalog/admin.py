from django.contrib import admin
from django.db.models import Count
from .models import Seed
from trade_offers.models import Offer

class OfferInline(admin.TabularInline):
    model = Offer
    extra = 0
    fields = ('quantity','wanted_crop','status')

@admin.register(Seed)
class SeedAdmin(admin.ModelAdmin):
    list_display = ('id','crop','variety','owner','quantity','harvest_year','offer_total')
    list_display_links = ('id','crop')
    list_filter = ('crop','harvest_year')
    search_fields = ('crop','variety','owner')
    ordering = ('crop','variety')
    list_per_page = 20
    readonly_fields = ('id',)
    inlines = [OfferInline]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_offers_count=Count('offers'))

    @admin.display(description='Предложений', ordering='_offers_count')
    def offer_total(self, obj):
        return obj._offers_count
