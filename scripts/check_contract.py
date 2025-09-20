# from web3 import Web3
# import json

# RPC = "https://api-unstable.shardeum.org"
# w3 = Web3(Web3.HTTPProvider(RPC))
# print("Connected:", w3.is_connected())

# # replace with your poll contract address
# POLL_ADDR = "0xA3c42CD8b11964dd6cF4Ae0a58cC65a77307dDb5"
# abi = json.load(open("evot/abi/Poll.json"))
# contract = w3.eth.contract(address=w3.to_checksum_address(POLL_ADDR), abi=abi)

# print("Available functions in contract:")
# for fn in contract.functions:
#     print("-", fn.fn_name)

# print("Question:", contract.functions.question().call())
# print("Total options:", contract.functions.totalOptions().call())
# print("Votes option 0:", contract.functions.getVotes(0).call())

from evot.web3utils import poll_contract

# Test read-only functions
print("Available candidates:")
total_options = poll_contract.functions.totalOptions().call()
for i in range(total_options):
    print(f"{i}: {poll_contract.functions.options(i).call()}")
