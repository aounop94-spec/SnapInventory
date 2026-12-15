"""Your next three tasks turn a list of predictions into a useful inventory."""
import csv
import io


def filter_predictions(predictions, threshold):
    return [p for p in predictions if p["confidence"] >= threshold]

def count_labels(predictions):
    """Return one dictionary entry per label, with its number of detections."""
    # TODO 4: Count the objects in the list you received.
    raise NotImplementedError("TODO 4 · Count each category in inventory.py")


def inventory_csv(counts):
    """Return CSV text with a category,count header, even for an empty inventory."""
    # TODO 5: Use the csv module and an in-memory text stream.
    raise NotImplementedError("TODO 5 · Export the inventory in inventory.py")