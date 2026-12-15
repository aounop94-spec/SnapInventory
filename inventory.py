"""Your next three tasks turn a list of predictions into a useful inventory."""
import csv
import io


def filter_predictions(predictions, threshold):
    return [p for p in predictions if p["confidence"] >= threshold]

def count_labels(predictions):
    counts = {}
    for p in predictions:
        label = p["label"]
        counts[label] = counts.get(label, 0) + 1
    return counts

def inventory_csv(counts):
    """Return CSV text with a category,count header, even for an empty inventory."""
    # TODO 5: Use the csv module and an in-memory text stream.
    raise NotImplementedError("TODO 5 · Export the inventory in inventory.py")