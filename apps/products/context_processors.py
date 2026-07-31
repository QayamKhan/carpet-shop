from django.conf import settings


def shop_info(request):
    return {
        'SHOP_NAME': getattr(settings, 'SHOP_NAME', 'Carpet Shop'),
        'SHOP_PHONE': getattr(settings, 'SHOP_PHONE', '0300-1234567'),
        'SHOP_WHATSAPP': getattr(settings, 'SHOP_WHATSAPP', '923001234567'),
        'SHOP_EMAIL': getattr(settings, 'SHOP_EMAIL', 'info@carpetshop.com'),
        'SHOP_ADDRESS': getattr(settings, 'SHOP_ADDRESS', 'Your City, Pakistan'),
        'SHOP_TAGLINE': getattr(settings, 'SHOP_TAGLINE', 'Quality Carpets, Curtains, Majlis & More'),
    }