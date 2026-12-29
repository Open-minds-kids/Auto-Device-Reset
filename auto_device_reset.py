import os
import subprocess
import sys
import time
import paramiko


def get_required_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        print(f"Missing required environment variable: {name}", file=sys.stderr)
        sys.exit(1)
    return value


def main() -> None:
    device_ip = get_required_env("DEVICE_IP")
    ssh_username = get_required_env("SSH_USERNAME")
    ssh_password = get_required_env("SSH_PASSWORD")

    while True:
        ping_response = subprocess.run(
            ["ping", "-c", "1", device_ip],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        if ping_response.returncode != 0:
            print(f"Device at {device_ip} is not responding to pings. Retrying...")
        else:
            print(f"Device at {device_ip} is responding to pings. Resetting with SSH...")
            ssh_client = paramiko.SSHClient()
            ssh_client.load_system_host_keys()
            ssh_client.set_missing_host_key_policy(paramiko.RejectPolicy())

            try:
                ssh_client.connect(
                    device_ip,
                    username=ssh_username,
                    password=ssh_password,
                )
                _, stdout, stderr = ssh_client.exec_command("set-default")
                _ = stdout.read().decode("utf-8").strip()
                error = stderr.read().decode("utf-8").strip()
                if error:
                    print(f"Error resetting device: {error}")
                else:
                    print("Device reset successfully.")
            except paramiko.AuthenticationException:
                print("Authentication failed. Check your SSH credentials.")
            except paramiko.SSHException as exc:
                print(f"SSH connection error (ensure device host key is in known_hosts): {exc}")
            finally:
                ssh_client.close()

        time.sleep(5)


if __name__ == "__main__":
    main()
