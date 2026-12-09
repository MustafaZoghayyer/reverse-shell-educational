"""
Shared configuration for the reverse shell educational project.

Reads from environment variables for flexibility:
    RS_HOST  -> attacker IP (default: 127.0.0.1)
    RS_PORT  -> listening port (default: 4444)
    RS_LOG   -> log level (DEBUG/INFO/WARNING/ERROR)
"""
import os

# Host where the listener runs (attacker machine)
HOST: str = os.getenv("RS_HOST", "127.0.0.1")

# Port the listener binds to
PORT: int = int(os.getenv("RS_PORT", "4444"))

# Logging level
LOG_LEVEL: str = os.getenv("RS_LOG", "INFO").upper()

# Message framing
BUFFER_SIZE: int = 4096
MAX_PAYLOAD_SIZE: int = 50 * 1024 * 1024  # 50 MB safety limit

# Directories
RECEIVED_DIR: str = "received_files"

# Encoding
ENCODING: str = "utf-8"
