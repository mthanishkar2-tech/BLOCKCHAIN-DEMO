import hashlib


def calculate_hash(file):

    sha256 = hashlib.sha256()

    while True:

        data = file.read(4096)

        if not data:
            break

        sha256.update(data)

    # Reset file pointer
    file.seek(0)

    return sha256.hexdigest()