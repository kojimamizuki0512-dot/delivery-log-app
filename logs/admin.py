from django.contrib import admin
from .models import DeliveryLog  # ← models.pyからDeliveryLogをインポート

# Register your models here.

admin.site.register(DeliveryLog)  # ← 管理画面にDeliveryLogを登録