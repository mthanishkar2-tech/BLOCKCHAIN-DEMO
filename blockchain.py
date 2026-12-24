import hashlib
import json
import os
from datetime import datetime


BLOCKCHAIN_FILE = "blockchain.json"


class Blockchain:

    def __init__(self):

        self.chain = []

        if os.path.exists(BLOCKCHAIN_FILE):

            self.load_blockchain()

        if len(self.chain) == 0:

            self.create_genesis_block()


    # -------------------------------
    # CREATE FIRST BLOCK
    # -------------------------------

    def create_genesis_block(self):

        genesis_block = {

            "index": 0,

            "timestamp": str(datetime.now()),

            "file_id": "GENESIS",

            "file_hash": "0",

            "previous_hash": "0"

        }

        genesis_block["hash"] = \
            self.calculate_block_hash(genesis_block)

        self.chain.append(genesis_block)

        self.save_blockchain()


    # -------------------------------
    # CALCULATE BLOCK HASH
    # -------------------------------

    def calculate_block_hash(self, block):

        block_data = (

            str(block["index"]) +

            block["timestamp"] +

            block["file_id"] +

            block["file_hash"] +

            block["previous_hash"]

        )

        return hashlib.sha256(
            block_data.encode()
        ).hexdigest()


    # -------------------------------
    # ADD FILE TO BLOCKCHAIN
    # -------------------------------

    def add_file(self, file_id, file_hash):

        previous_block = self.chain[-1]

        new_block = {

            "index": len(self.chain),

            "timestamp": str(datetime.now()),

            "file_id": file_id,

            "file_hash": file_hash,

            "previous_hash": previous_block["hash"]

        }

        new_block["hash"] = \
            self.calculate_block_hash(new_block)

        self.chain.append(new_block)

        self.save_blockchain()

        return new_block


    # -------------------------------
    # FIND FILE
    # -------------------------------

    def find_file(self, file_id):

        for block in self.chain:

            if block["file_id"] == file_id:

                return block

        return None


    # -------------------------------
    # SAVE BLOCKCHAIN
    # -------------------------------

    def save_blockchain(self):

        with open(
            BLOCKCHAIN_FILE,
            "w"
        ) as file:

            json.dump(
                self.chain,
                file,
                indent=4
            )


    # -------------------------------
    # LOAD BLOCKCHAIN
    # -------------------------------

    def load_blockchain(self):

        with open(
            BLOCKCHAIN_FILE,
            "r"
        ) as file:

            self.chain = json.load(file)


    # -------------------------------
    # VERIFY BLOCKCHAIN
    # -------------------------------

    def verify_chain(self):

        for i in range(
            1,
            len(self.chain)
        ):

            current = self.chain[i]

            previous = self.chain[i - 1]


            # Check current block hash

            calculated_hash = \
                self.calculate_block_hash(current)

            if current["hash"] != calculated_hash:

                return False


            # Check previous hash

            if current["previous_hash"] \
                    != previous["hash"]:

                return False


        return True