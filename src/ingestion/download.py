
import os
import gzip
import shutil
import hashlib
import urllib.request
import logging


SOURCE_URL = (
    "https://huggingface.co/datasets/"
    "criteo/criteo-attribution-dataset/resolve/"
    "904188a63cbad78bee43cd26ff5ee4ac77903986/"
    "criteo_attribution_dataset.tsv.gz"
)

EXPECTED_SHA256 = (
    "94ac7a465564349bc7ba008602211d5990a3c53cc133abc0aadef61ea2391a98"
)


def calculate_checksum(file_path):
    """Calculate SHA256 checksum of a file."""

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(8 * 1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def download_dataset(destination_path):
    """Download the Criteo dataset."""

    if os.path.exists(destination_path):
        logging.info("Dataset archive already exists.")
        return destination_path

    os.makedirs(os.path.dirname(destination_path), exist_ok=True)

    temp_path = destination_path + ".part"

    try:
        urllib.request.urlretrieve(SOURCE_URL, temp_path)

        checksum = calculate_checksum(temp_path)

        if checksum != EXPECTED_SHA256:
            raise ValueError("Dataset checksum verification failed.")

        os.replace(temp_path, destination_path)

        logging.info("Dataset downloaded and verified.")

        return destination_path

    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def extract_dataset(archive_path, output_path):
    """Extract the compressed dataset."""

    if os.path.exists(output_path):
        logging.info("Extracted dataset already exists.")
        return output_path

    temp_path = output_path + ".part"

    try:
        with gzip.open(archive_path, "rb") as source:
            with open(temp_path, "wb") as destination:
                shutil.copyfileobj(source, destination)

        if os.path.getsize(temp_path) == 0:
            raise ValueError("Extracted dataset is empty.")

        os.replace(temp_path, output_path)

        logging.info("Dataset extraction completed.")

        return output_path

    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise
