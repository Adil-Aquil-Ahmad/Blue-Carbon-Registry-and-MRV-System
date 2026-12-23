import os

try:  # read blue-carbon-backend/.env if python-dotenv is installed
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Blockchain config
RPC_URL = "http://127.0.0.1:8545"
PRIVATE_KEY = os.getenv("PRIVATE_KEY", "")  # set in .env; see .env.example
CONTRACT_ADDRESS = "0x5FbDB2315678afecb367f032d93F642f64180aa3"  # Update after deploy
CONTRACT_ABI_PATH = "contracts/BlueCarbonRegistry.json"

# Database config
DB_URL = f"sqlite:///{os.path.abspath('bluecarbon.db')}"

# IPFS config
IPFS_HOST = "/ip4/127.0.0.1/tcp/5001/http"
