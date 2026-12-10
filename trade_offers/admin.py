from django.contrib import admin, messages
from .models import Offer
from exchange_history.models import Exchange

class ExchangeInline(admin.TabularInline):
    model = Exchange
    extra = 0
    fields = ('requester','requester_seed','offered_quantity','requested_quantity','status')
    show_change_link = True

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('id','seed','seed_owner','quantity','wanted_crop','status')
    list_filter = ('status','seed__crop')
    search_fields = ('seed__crop','seed__variety','seed__owner','wanted_crop')
    list_select_related = ('seed',)
    list_per_page = 20
    inlines = [ExchangeInline]
    actions = ['close_offers','reopen_offers']

    @admin.display(description='Владелец', ordering='seed__owner')
    def seed_owner(self, obj):
        return obj.seed.owner

    @admin.action(description='Закрыть выбранные предложения')
    def close_offers(self, request, queryset):
        amount = queryset.update(status='closed')
        self.message_user(request, f'Закрыто: {amount}', messages.SUCCESS)

    @admin.action(description='Повторно открыть выбранные предложения')
    def reopen_offers(self, request, queryset):
        amount = queryset.update(status='open')
        self.message_user(request, f'Открыто: {amount}', messages.SUCCESS)
