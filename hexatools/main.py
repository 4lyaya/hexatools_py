import os
import sys
import subprocess
import shutil
from pathlib import Path


# --- Helper Functions for Style ---
class Colors:
    GREEN = "\033[32m"
    RED = "\033[31m"
    BLUE = "\033[34m"
    CYAN = "\033[1;36m"
    RESET = "\033[0m"


def print_success(msg):
    print(f"  {Colors.GREEN}✔{Colors.RESET} {msg}")


def print_error(msg):
    print(f"  {Colors.RED}✘{Colors.RESET} {msg}")


def print_info(msg):
    print(f"  {Colors.BLUE}ℹ{Colors.RESET} {msg}")


def print_header(msg):
    print(f"\n{Colors.CYAN}{msg}{Colors.RESET}")


def prompt_input(label):
    try:
        return input(f"  {label}").strip()
    except EOFError:
        return ""


# --- Logic Functions ---


def run_command(command, shell=True, cwd=None):
    """Menjalankan command system dengan output real-time"""
    try:
        subprocess.run(command, shell=shell, check=True, cwd=cwd)
    except subprocess.CalledProcessError as e:
        print_error(f"Gagal menjalankan perintah: {e}")


def check_requirements():
    print_header("Environment Check")
    tools = ["node", "npm", "composer", "php", "git", "code"]
    for tool in tools:
        if shutil.which(tool):
            print_success(f"{tool}: Installed")
        else:
            print_error(f"{tool}: Not found")
    print("")


def handle_port_kill(port):
    print_header("Port Killer")
    print_info(f"Checking process on port {port}...")

    # Mencari PID menggunakan netstat (Windows)
    try:
        output = subprocess.check_output(
            f"netstat -ano | findstr :{port}", shell=True
        ).decode()
        if not output:
            raise Exception()

        # Ambil PID (kolom terakhir)
        lines = output.strip().split("\n")
        pid = lines[0].strip().split()[-1]

        print_info(f"Process PID: {pid}. Killing process...")
        run_command(f"taskkill /F /PID {pid}")
        print_success(f"Port {port} freed.")
    except:
        print_error(f"No process found on port {port}")


def setup_virtual_host(project_name):
    print_info(f"Setting up Virtual Host for {project_name}.test ...")
    host_path = r"C:\Windows\System32\drivers\etc\hosts"
    new_line = f"\n127.0.0.1       {project_name}.test"

    try:
        with open(host_path, "a") as f:
            f.write(new_line)
        print_success(f"Domain http://{project_name}.test added to hosts file!")
    except PermissionError:
        print_error("Failed to write to hosts file. PLEASE RUN AS ADMINISTRATOR!")


def handle_build():
    print_header("HEXATOOLS BUILD WIZARD")
    print("-" * 38)

    # 1. Pilih Tipe Project
    print(" Select project type:")
    print("  1) Web Application (Laravel/Express)")
    print("  2) Frontend Framework (React/Vite)")
    choice = prompt_input(" > ")

    # 2. Tentukan Lokasi
    print_header("Setup Project Location")
    print(" Select installation directory:")
    print("  1) Laragon (C:\\laragon\\www)")
    print("  2) XAMPP (C:\\xampp\\htdocs)")
    print("  3) Current Directory")
    loc_choice = prompt_input(" > ")

    if loc_choice == "1":
        target_base = Path("C:/laragon/www")
        is_localhost = True
    elif loc_choice == "2":
        target_base = Path("C:/xampp/htdocs")
        is_localhost = True
    else:
        target_base = Path.cwd()
        is_localhost = False

    project_name = prompt_input(" Enter Project Name: ")
    final_path = target_base / project_name

    print(f"\nTarget directory: {final_path}")

    # 3. Logic Framework
    framework = ""
    if choice == "1":
        print_header("Select Backend Framework")
        print("  1) Laravel")
        print("  2) Express.js")
        fw_choice = prompt_input(" > ")

        if fw_choice == "1":
            print_header("Select Laravel Version")
            print("  1) Latest")
            print("  2) Versi 10.x")
            ver = prompt_input(" > ")

            pkg = "laravel/laravel" if ver == "1" else "laravel/laravel:^10.0"
            framework = f"Laravel ({'Latest' if ver == '1' else '10.x'})"

            print_info(f"Running: composer create-project {pkg}")
            run_command(f'composer create-project {pkg} "{final_path}"')
        else:
            framework = "Express.js"
            final_path.mkdir(parents=True, exist_ok=True)
            print_info("Initializing Express project...")
            run_command("npm init -y", cwd=final_path)
            run_command("npm install express", cwd=final_path)
    else:
        framework = "React (Vite)"
        print_info(f"Running: npm create vite@latest {project_name}")
        # Menjalankan vite dengan argumen otomatis
        run_command(
            f"npm create vite@latest {project_name} -- --template react",
            cwd=target_base,
        )

    print_header("Finalizing")
    print_success(f"Project {project_name} ({framework}) created successfully!")

    if is_localhost:
        setup_virtual_host(project_name)

    open_vs = prompt_input("Open in VS Code? (y/n): ")
    if open_vs.lower() == "y":
        run_command(f'code "{final_path}"')


# def print_usage():
#     print(
#         f"""
# {Colors.CYAN}
# ╔═╗╦═╗╔═╗╔═╗╔╦╗╔═╗╔═╗╦  ╦
# ╠═╝╠╦╝║╣ ║ ╦ ║ ║ ║║ ║║  ║
# ╩  ╩╚═╚═╝╚═╝ ╩ ╚═╝╚═╝╩═╝╩═╝
#   Master CLI Tool by HEXA (Python Version){Colors.RESET}

# Usage:
#   hexatools build           - Interactive wizard to create a new project
#   hexatools port kill <port> - Kill a process running on a specific port
#   hexatools check           - Check environment requirements
#   hexatools help            - Show this help message
# """
#     )


def print_menu():
    print(
        f"""
{Colors.CYAN}
╔═╗╦═╗╔═╗╔═╗╔╦╗╔═╗╔═╗╦  ╦
╠═╝╠╦╝║╣ ║ ╦ ║ ║ ║║ ║║  ║
╩  ╩╚═╚═╝╚═╝ ╩ ╚═╝╚═╝╩═╝╩═╝
  Master CLI Tool by HEXA (Interactive Mode){Colors.RESET}

Menu Utama:
  1) Build New Project (Wizard)
  2) Kill Process on Port
  3) Check Requirements
  4) Exit
"""
    )


# --- Main Entry Point ---


def main():
    while True:
        print_menu()
        choice = prompt_input("Pilih menu > ")

        if choice == "1":
            handle_build()
        elif choice == "2":
            port = prompt_input("Masukkan nomor port > ")
            handle_port_kill(port)
        elif choice == "3":
            check_requirements()
        elif choice == "4" or choice.lower() == "exit":
            print_info("Keluar dari HEXATOOLS. Sampai jumpa!")
            sys.exit()
        else:
            print_error("Pilihan tidak valid, silakan coba lagi.")

        # Pause after task is done before returning to menu
        print("\n" + "=" * 40)
        input("Tekan Enter untuk kembali ke menu utama...")


if __name__ == "__main__":
    main()
