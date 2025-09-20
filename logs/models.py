from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class DeliveryLog(models.Model):
    """配達実績を記録するモデル"""
    
    # どのユーザーの記録かを紐付ける
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # 店の名前（最大100文字のテキスト）
    restaurant_name = models.CharField(max_length=100)
    
    # 報酬額（整数）
    fee = models.IntegerField()
    
    # 距離（小数点ありの数値）
    distance = models.FloatField(blank=True, null=True) # 任意入力に
    
    # 記録日時（レコード作成時に自動で現在日時を保存）
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # 管理画面などで見やすいように、文字列でモデルを表す
        return f"{self.user.username} - {self.restaurant_name} ({self.created_at.strftime('%Y-%m-%d')})"