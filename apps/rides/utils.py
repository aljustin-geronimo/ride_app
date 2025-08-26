from django.db.models import F

def sort_rides(queryset, sort_by=None, sort_order='asc', lat=None, lng=None):
    prefix = '' if sort_order.lower() == 'asc' else '-'

    if sort_by == 'pickup_time':
        return queryset.order_by(f'{prefix}pickup_time')

    elif sort_by == 'distance' and lat and lng:
        return queryset.annotate(
            distance=((F('pickup_latitude') - float(lat))**2 +
                      (F('pickup_longitude') - float(lng))**2)
        ).order_by(f'{prefix}distance')

    return queryset
