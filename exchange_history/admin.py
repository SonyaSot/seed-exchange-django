from django.contrib import admin
from .models import Exchange

@admin.register(Exchange)
class ExchangeAdmin(admin.ModelAdmin):
    list_display = ('id','requester','offer','requester_seed','offered_quantity','requested_quantity','status')
    list_filter = ('status',)
    search_fields = ('requester','offer__seed__crop','requester_seed__crop')
    list_select_related = ('offer__seed','requester_seed')
    list_per_page = 20
admin.site.site_header = 'Обмен семенами — администрирование'
admin.site.site_title = 'Администрирование обмена семенами'
admin.site.index_title = 'Каталог, предложения и история обменов'
