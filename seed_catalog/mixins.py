"""Повторное использование заголовков и параметров пагинации в CBV."""
class DataMixin:
    page_title = 'Обмен семенами'
    paginate_by = 6
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = self.page_title
        return context
