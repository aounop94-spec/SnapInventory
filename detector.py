"""Student module (TODOs 1-2): loads the pretrained object detector and runs it on a photo."""
from vision import load_model


def initialize_detector():
    """Load and return the pretrained object detector."""
    return load_model()


def detect_objects(model, photo):
    """Run the detector on a decoded photo and return raw predictions."""
    return model.predict(photo)