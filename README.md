# Auto Device Reset

Auto Device Reset is a Python utility that monitors a network device via `ping` and resets it over SSH (`set-default`) when it responds.

## Requirements

- Python 3.x
- Paramiko (`pip install paramiko`)
- The target device's SSH host key added to your system `known_hosts` (e.g. via `ssh-keyscan`)

## Usage

Set the target device and credentials via environment variables:

```bash
export DEVICE_IP="192.168.1.10"
export SSH_USERNAME="your_username"
export SSH_PASSWORD="your_password"
python3 auto_device_reset.py
```

The script pings the device every 5 seconds until interrupted with `Ctrl+C`.

## Security Notes

- Credentials are read strictly from environment variables rather than hardcoded in source.
- SSH host keys are verified against your system `known_hosts` (`RejectPolicy`).

## License

MIT License — see [LICENSE](LICENSE) for details.
