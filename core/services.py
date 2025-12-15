from django.utils import timezone
from .models import Token


def generate_token(doctor):
    """
    Generates the next token for a doctor for today
    """

    today = timezone.now().date()

    # Get the last token for this doctor today
    last_token = Token.objects.filter(
        doctor=doctor,
        date=today
    ).order_by('-token_number').first()

    # Decide next token number
    if last_token:
        next_token_number = last_token.token_number + 1
    else:
        next_token_number = 1

    # Create token
    token = Token.objects.create(
        doctor=doctor,
        token_number=next_token_number,
        date=today,
        status='WAITING'
    )

    return token
def get_estimated_wait_time(token):
    """
    Calculates estimated waiting time in minutes
    """

    # Count patients ahead
    patients_ahead = Token.objects.filter(
        doctor=token.doctor,
        date=token.date,
        status='WAITING',
        token_number__lt=token.token_number
    ).count()

    avg_time = token.doctor.avg_consult_time

    return patients_ahead * avg_time
