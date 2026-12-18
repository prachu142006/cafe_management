from django.shortcuts import render, redirect, get_object_or_404

from .models import CafeItem
from .forms import CafeItemForm


# Display all items
def item_list(request):

    items = CafeItem.objects.all().order_by('id')

    return render(
        request,
        'cafe/item_list.html',
        {'items': items}
    )


# Add item
def item_create(request):

    if request.method == 'POST':

        form = CafeItemForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('item_list')

    else:
        form = CafeItemForm()

    return render(
        request,
        'cafe/item_form.html',
        {
            'form': form,
            'title': 'Add Cafe Item'
        }
    )


# Update item
def item_update(request, pk):

    item = get_object_or_404(CafeItem, pk=pk)

    if request.method == 'POST':

        form = CafeItemForm(
            request.POST,
            instance=item
        )

        if form.is_valid():
            form.save()
            return redirect('item_list')

    else:
        form = CafeItemForm(instance=item)

    return render(
        request,
        'cafe/item_form.html',
        {
            'form': form,
            'title': 'Update Cafe Item'
        }
    )


# Delete item
def item_delete(request, pk):

    item = get_object_or_404(CafeItem, pk=pk)

    if request.method == 'POST':

        item.delete()

        return redirect('item_list')

    return render(
        request,
        'cafe/confirm_delete.html',
        {'item': item}
    )