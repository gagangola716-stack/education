from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Paper
from .utils import extract_text_from_pdf
import threading

def process_pdf_background(paper_id):
    try:
        paper = Paper.objects.get(id=paper_id)
        if paper.pdf_file:
            text = extract_text_from_pdf(paper.pdf_file.path)
            if text:
                paper.extracted_text = text
                # Use update to prevent recursive post_save triggers
                Paper.objects.filter(id=paper_id).update(extracted_text=text)
    except Exception as e:
        print(f"Failed to process PDF for Paper {paper_id}: {e}")

@receiver(post_save, sender=Paper)
def extract_pdf_text_on_save(sender, instance, created, **kwargs):
    # Only process if we have a file and haven't extracted text yet
    if instance.pdf_file and not instance.extracted_text:
        # Run in a separate thread so it doesn't block the UI
        thread = threading.Thread(target=process_pdf_background, args=(instance.id,))
        thread.start()
