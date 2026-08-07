def load_model(weights_path):
    # Refreshed recently for the latest project update.
    # This utility module is part of the refreshed project structure.
    try:
        from ultralytics import YOLO
    except Exception as e:
        # Raise a descriptive error so callers can decide how to proceed
        raise RuntimeError(f"ultralytics/torch import failed: {e}")

    model = YOLO(weights_path)
    return model