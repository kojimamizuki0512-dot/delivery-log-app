from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import DeliveryLogForm
from .models import DeliveryLog
from django.db.models import Sum, Count, Avg

@login_required
def index(request):
    # 現在ログインしているユーザーの配達記録を取得
    logs = DeliveryLog.objects.filter(user=request.user).order_by('-created_at')
    
    # aggregateを使って集計データを計算
    dashboard_data = logs.aggregate(
        total_fee=Sum('fee'),
        total_count=Count('id'),
        average_fee=Avg('fee')
    )
    
    # テンプレートに渡すデータ（コンテキスト）を準備
    context = {
        'logs': logs,
        'dashboard': dashboard_data
    }
    
    return render(request, 'logs/index.html', context)

@login_required
def add_log(request):
    if request.method == 'POST':
        form = DeliveryLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.user = request.user
            log.save()
            return redirect('index')
    else:
        form = DeliveryLogForm()
    
    return render(request, 'logs/add_log.html', {'form': form})

@login_required
def edit_log(request, log_id):
    log = get_object_or_404(DeliveryLog, id=log_id)

    # 他のユーザーが編集しようとしたらアクセスを拒否
    if log.user != request.user:
        return HttpResponseForbidden("この記録を編集する権限はありません。")

    if request.method == 'POST':
        # フォームにPOSTされたデータと、更新対象のインスタンスを渡す
        form = DeliveryLogForm(request.POST, instance=log)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        # 既存のデータで初期化されたフォームを表示
        form = DeliveryLogForm(instance=log)
    
    return render(request, 'logs/edit_log.html', {'form': form, 'log': log})

@login_required
def delete_log(request, log_id):
    log = get_object_or_404(DeliveryLog, id=log_id)

    # 他のユーザーが削除しようとしたらアクセスを拒否
    if log.user != request.user:
        return HttpResponseForbidden("この記録を削除する権限はありません。")

    if request.method == 'POST':
        log.delete()
        return redirect('index')

    return render(request, 'logs/delete_confirm.html', {'log': log})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # アカウント作成後に自動的にログインさせる
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})