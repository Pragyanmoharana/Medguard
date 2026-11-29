from django.utils import timezone

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Medicine
from .serializers import MedicineSerializer
from .auth_serializers import SignupSerializer


# Medicine List: GET and POST
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def medicine_list(request):

    if request.method == 'GET':
        medicines = Medicine.objects.filter(user=request.user)
        serializer = MedicineSerializer(medicines, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = MedicineSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Medicine Detail: GET, PUT, PATCH and DELETE
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def medicine_detail(request, pk):

    try:
        medicine = Medicine.objects.get(pk=pk, user=request.user)
    except Medicine.DoesNotExist:
        return Response(
            {'error': 'Medicine not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = MedicineSerializer(medicine)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = MedicineSerializer(medicine, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PATCH':
        serializer = MedicineSerializer(
            medicine,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        medicine.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# Expiry Status API
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def expiry_status(request):

    today = timezone.localdate()
    medicines = Medicine.objects.filter(user=request.user)

    expired = []
    expiring_soon = []
    safe = []

    for medicine in medicines:

        days_remaining = (medicine.expiry_date - today).days

        serializer = MedicineSerializer(medicine)
        medicine_data = serializer.data

        medicine_data['days_remaining'] = days_remaining

        if days_remaining < 0:
            medicine_data['status'] = 'Expired'
            expired.append(medicine_data)

        elif days_remaining <= 30:
            medicine_data['status'] = 'Expiring Soon'
            expiring_soon.append(medicine_data)

        else:
            medicine_data['status'] = 'Safe'
            safe.append(medicine_data)

    return Response({
        'expired': expired,
        'expiring_soon': expiring_soon,
        'safe': safe,
        'summary': {
            'total': medicines.count(),
            'expired': len(expired),
            'expiring_soon': len(expiring_soon),
            'safe': len(safe),
        }
    })


# Dashboard Statistics API
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):

    today = timezone.localdate()
    next_30_days = today + timezone.timedelta(days=30)

    medicines = Medicine.objects.filter(user=request.user)

    total = medicines.count()

    expired = medicines.filter(
        expiry_date__lt=today
    ).count()

    expiring_soon = medicines.filter(
        expiry_date__gte=today,
        expiry_date__lte=next_30_days
    ).count()

    safe = medicines.filter(
        expiry_date__gt=next_30_days
    ).count()

    return Response({
        'total_medicines': total,
        'expired_medicines': expired,
        'expiring_soon': expiring_soon,
        'safe_medicines': safe,
    })


# User Signup API
@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):

    serializer = SignupSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                'message': 'Account created successfully!',
                'user': serializer.data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )