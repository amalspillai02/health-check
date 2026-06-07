from servers import servers
import paramiko

servers= servers[0]


SERVER_IP = servers["host"]
USERNAME = servers["username"]
PASSWORD = servers["password"]

ssh = paramiko.SSHClient()

ssh.set_missing_host_key_policy(
    paramiko.AutoAddPolicy()
)

print("Connecting to server...")

ssh.connect(
    hostname=SERVER_IP,
    username=USERNAME,
    password=PASSWORD
)

print("Connected successfully")


def run_command(command):

    stdin, stdout, stderr = ssh.exec_command(
        command
    )

    return stdout.read().decode().strip()


hostname = run_command("hostname")

ram = run_command(
    "free | awk '/Mem/{printf(\"%.2f\"), $3/$2 * 100}'"
)

disk = run_command(
    "df -h / | awk 'NR==2 {print $5}'"
)

docker = run_command(
    "systemctl is-active docker"
)

nginx = run_command(
    "systemctl is-active nginx"
)

print("\n========================")
print("SERVER HEALTH REPORT")
print("========================")

print("Hostname :", hostname)
print("RAM      :", ram + "%")
print("Disk     :", disk)
print("Docker   :", docker)
print("Nginx    :", nginx)

ssh.close()