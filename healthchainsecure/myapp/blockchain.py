import json
import os
from web3 import Web3
from solcx import compile_source, install_solc
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Setup
install_solc("0.8.0")

ganache_url = "http://127.0.0.1:7545"
w3 = Web3(Web3.HTTPProvider(ganache_url))

# Check connection
if not w3.is_connected():
    raise Exception("Failed to connect to Ganache on port 7545")

w3.eth.default_account = w3.eth.accounts[0]
print(f"Connected to Ganache. Default account: {w3.eth.default_account}")

# File paths
sol_path = r"C:\Users\SAJJAD\PycharmProjects\healthchainsecure\blockchain\contract\prescription.sol"
deploy_info_path = r"C:\Users\SAJJAD\PycharmProjects\healthchainsecure\blockchain\contract\prescription_deployed.json"

# Read prescription smart contract
with open(sol_path, "r") as file:
    contract_source = file.read()

compiled_sol = compile_source(contract_source, solc_version="0.8.0")
contract_interface = compiled_sol['<stdin>:PrescriptionRecord']

print("Prescription Contract compiled successfully")

# Check if already deployed
if os.path.exists(deploy_info_path):
    with open(deploy_info_path, "r") as f:
        deploy_data = json.load(f)

    contract_address = deploy_data["address"]
    abi = deploy_data["abi"]

    contract = w3.eth.contract(address=contract_address, abi=abi)
    print("✔ Prescription Contract Loaded:", contract_address)

else:
    # Deploy contract
    PrescriptionContract = w3.eth.contract(
        abi=contract_interface['abi'],
        bytecode=contract_interface['bin']
    )
    tx_hash = PrescriptionContract.constructor().transact()
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

    contract_address = tx_receipt.contractAddress
    abi = contract_interface["abi"]

    with open(deploy_info_path, "w") as f:
        json.dump({"address": contract_address, "abi": abi}, f)

    contract = w3.eth.contract(address=contract_address, abi=abi)
    print("✅ Prescription Contract Deployed:", contract_address)


# SAFE FUNCTION WRAPPERS
def safe_contract_call(func, *args):
    try:
        contract_func = getattr(contract.functions, func)
        return contract_func(*args).call()
    except Exception as e:
        logger.error(f"Contract call '{func}' failed: {e}")
        raise


def safe_contract_transact(func, *args):
    try:
        contract_func = getattr(contract.functions, func)
        tx_hash = contract_func(*args).transact()
        return w3.eth.wait_for_transaction_receipt(tx_hash)
    except Exception as e:
        logger.error(f"Contract transaction '{func}' failed: {e}")
        raise
