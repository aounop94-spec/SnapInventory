import csv
import io
def filter_predictions(predictions, threshold):
    """Return predictions with confidence greater than or equal to threshold."""
    return [
        item for item in predictions
        if item["confidence"] >= threshold
    ]
def count_labels(predictions):
    """Return a dictionary mapping each label to its occurrence count."""
    counts = {}
    for item in predictions:
        label = item["label"]
        if label in counts:
            counts[label] += 1
        else:
            counts[label] = 1
    return counts
def inventory_csv(counts):
    for category, count in counts.items():
        writer.writerow([category, count])
    return output.getvalue()python -m unittest tests.test_lab.TestTodo5 -v