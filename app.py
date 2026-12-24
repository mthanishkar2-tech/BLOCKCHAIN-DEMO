from flask import Flask, render_template, request

from blockchain import Blockchain

from hashing import calculate_hash

import uuid


app = Flask(__name__)


# Create blockchain object

blockchain = Blockchain()


# =================================
# HOME PAGE
# =================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# =================================
# REGISTER FILE
# =================================

@app.route(
    "/register",
    methods=["POST"]
)
def register():

    file = request.files.get("file")


    if not file:

        return render_template(
            "index.html",
            error="Please select a file."
        )


    # Generate SHA-256

    file_hash = calculate_hash(file)


    # Generate File ID

    file_id = str(
        uuid.uuid4()
    )[:8]


    # Add to blockchain

    block = blockchain.add_file(
        file_id,
        file_hash
    )


    return render_template(

        "index.html",

        register_success=True,

        file_id=file_id,

        file_hash=file_hash,

        block_index=block["index"]

    )


# =================================
# VERIFY FILE
# =================================

@app.route(
    "/verify",
    methods=["POST"]
)
def verify():

    file = request.files.get("file")

    file_id = request.form.get(
        "file_id"
    )


    if not file or not file_id:

        return render_template(

            "index.html",

            error=
            "Please provide both file and File ID."

        )


    # Generate hash of uploaded file

    new_hash = calculate_hash(file)


    # Find original blockchain record

    block = blockchain.find_file(
        file_id
    )


    if not block:

        return render_template(

            "index.html",

            error=
            "File ID not found in blockchain."

        )


    original_hash = block["file_hash"]


    # Compare hashes

    if new_hash == original_hash:

        result = "AUTHENTIC"

    else:

        result = "TAMPERED"


    return render_template(

        "index.html",

        verification=True,

        result=result,

        original_hash=original_hash,

        new_hash=new_hash

    )


# =================================
# VIEW BLOCKCHAIN
# =================================

@app.route("/blockchain")
def show_blockchain():

    return {

        "chain": blockchain.chain,

        "valid": blockchain.verify_chain()

    }


# =================================
# RUN SERVER
# =================================

if __name__ == "__main__":

    app.run(
        debug=True
    )