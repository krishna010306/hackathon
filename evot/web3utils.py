from web3 import Web3
import json
from django.conf import settings

w3 = Web3(Web3.HTTPProvider(settings.SHARDEUM_RPC))

def load_abi(path):
    with open(path) as f:
        return json.load(f)

poll_abi = load_abi("evot/abi/Poll.json")
feedback_abi = load_abi("evot/abi/Feedback.json")

poll_contract = w3.eth.contract(address=w3.to_checksum_address(settings.POLL_CONTRACT_ADDRESS), abi=poll_abi)
feedback_contract = w3.eth.contract(address=w3.to_checksum_address(settings.FEEDBACK_CONTRACT_ADDRESS), abi=feedback_abi)

def send_tx(tx_dict):
    signed = w3.eth.account.sign_transaction(tx_dict, settings.RELAYER_PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
    return w3.to_hex(tx_hash)
