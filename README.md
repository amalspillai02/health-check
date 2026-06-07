# Health Check

A simple Python script to connect to a remote server using SSH and retrieve basic system health metrics.

## What it does

- Connects to a server over SSH using credentials defined in `servers.py`
- Retrieves:
  - Hostname
  - RAM usage percentage
  - Disk usage for the root filesystem
  - Docker service status
  - Nginx service status
- Prints a formatted server health report to the console

## Files

- `health-check.py` - main script that connects to the remote server and runs health commands.
- `servers.py` - server connection configuration list.
- `requirements.txt` - Python dependencies required to run the script.

## Requirements

- Python 3.8+ (recommended)
- SSH access to the remote server
- `paramiko` dependency installed

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure your target server in `servers.py`:

```python
servers = [
    {
        "name": "name",
        "host": "ip",
        "username": "user",
        "password": "pass"
    },
]
```

Replace `ip`, `user`, and `pass` with your actual server details.

## Run

```bash
python health-check.py
```

## Notes

- The script currently uses the first server entry in `servers.py`.
- If your server requires SSH key authentication, modify `health-check.py` to use keys instead of username/password.
- The disk usage command checks the root filesystem only.
