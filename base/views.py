from django.http import HttpResponse
from .models import TextRecord

# /add endpoint
def add_record(request):
    TextRecord.objects.create(content="This is a sample text by Arielle")
    return HttpResponse("Record added successfully!")

# /show endpoint
def show_records(request):
    records = TextRecord.objects.all()
    output = ""

    for record in records:
        output += record.content + "<br>"

    return HttpResponse(output)
