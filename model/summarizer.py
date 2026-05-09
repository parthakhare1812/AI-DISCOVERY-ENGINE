from transformers import pipeline

summarizer = pipeline('summarization')


def generate_summary(text):
    summary = summarizer(text, max_length=40, min_length=10, do_sample=False)
    return summary[0]['summary_text']