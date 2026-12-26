# lab_logic.py
# This module contains the project's data and reusable Python functions.

# Tuples: fixed options used by the application.
SAMPLE_TYPES = ("Water", "Food", "Swab", "Culture", "Soil", "Other")
SAMPLE_STATUSES = ("Received", "Under Testing", "Completed", "Archived")


def add_sample(sample_id, sample_type, source, date_received, status, notes,
               samples, sample_ids):
    """Validate and add one sample record to the list."""
    clean_id = sample_id.strip().upper()

    if clean_id == "":
        raise ValueError("Sample ID cannot be empty.")

    if clean_id in sample_ids:
        raise ValueError("This Sample ID already exists. Enter a unique ID.")

    if sample_type not in SAMPLE_TYPES:
        raise ValueError("Please select a valid sample type.")

    if status not in SAMPLE_STATUSES:
        raise ValueError("Please select a valid sample status.")

    # Dictionary: one sample's details are stored as key-value pairs.
    new_sample = {
        "sample_id": clean_id,
        "sample_type": sample_type,
        "source": source.strip(),
        "date_received": date_received,
        "status": status,
        "notes": notes.strip()
    }

    # List method: append adds the dictionary to the records list.
    samples.append(new_sample)

    # Set: keeps track of unique IDs.
    sample_ids.add(clean_id)

    return new_sample


def search_samples(samples, search_text):
    """Linear search: find records containing the search text."""
    matches = []
    search_text = search_text.strip().lower()

    for sample in samples:
        searchable_text = (
            sample["sample_id"] + " " +
            sample["sample_type"] + " " +
            sample["source"] + " " +
            sample["status"]
        ).lower()

        if search_text in searchable_text:
            matches.append(sample)

    return matches


def get_sample_by_id(samples, sample_id):
    """Return one sample dictionary if its ID is found."""
    for sample in samples:
        if sample["sample_id"] == sample_id:
            return sample
    return None


def update_sample_status(samples, sample_id, new_status):
    """Update the status of a selected sample."""
    if new_status not in SAMPLE_STATUSES:
        raise ValueError("Invalid status.")

    sample = get_sample_by_id(samples, sample_id)
    if sample is None:
        raise ValueError("Sample was not found.")

    sample["status"] = new_status


def delete_sample(samples, sample_id, sample_ids):
    """Delete a sample from the list and remove its ID from the set."""
    sample = get_sample_by_id(samples, sample_id)

    if sample is None:
        raise ValueError("Sample was not found.")

    samples.remove(sample)
    sample_ids.discard(sample_id)


def count_by_status(samples, required_status):
    """Count samples that have a particular status using a loop."""
    total = 0

    for sample in samples:
        if sample["status"] == required_status:
            total += 1

    return total


def count_by_type(samples):
    """Create a dictionary containing the number of samples of each type."""
    counts = {}

    for sample in samples:
        sample_type = sample["sample_type"]

        if sample_type in counts:
            counts[sample_type] += 1
        else:
            counts[sample_type] = 1

    return counts


def count_records_recursive(samples, index=0):
    """Recursion example: count records by moving through the list."""
    if index == len(samples):
        return 0

    return 1 + count_records_recursive(samples, index + 1)
