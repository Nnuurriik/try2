from .models import Product, Category
from modeltranslation.translator import TranslationOptions,register

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name',)

@register(Category)
class ProductTranslationOptions(TranslationOptions):
    fields = ('category_name',)