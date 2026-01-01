import os
import time
import platform
import socket
import requests
from rich import print
from rich.console import Console
from rich.panel import Panel
from rich.prompt import IntPrompt
from rich.align import Align

console = Console()

# ================= BASIC =================
VERSION = "1.1"
AUTHOR = "Learning Project"
PURPOSE = "Python Tool on Termux"

def clear():
    os.system("clear")

def pause():
    input("\n[grey]Enter চাপুন Menu তে ফেরত যেতে...[/grey]")

# ================= ANIMATED BANNER =================
def animated_banner():
    clear()
    text = "UTILITY TOOL"
    for i in range(1, len(text) + 1):
        clear()
        console.print(
            Align.center(
                Panel(
                    f"[bold cyan]{text[:i]}[/bold cyan]",
                    title="[bold red]STARTING[/bold red]",
                    style="blue"
                )
            )
        )
        time.sleep(0.15)
    time.sleep(0.5)

# ================= MAIN BANNER =================
def banner():
    console.print(
        Panel(
            f"""
[bold cyan]UTILITY TOOL[/bold cyan]

[green]Version :[/green] {VERSION}
[green]Author  :[/green] {AUTHOR}
[green]Purpose :[/green] {PURPOSE}
            """,
            title="[bold red]MAIN MENU[/bold red]",
            style="blue"
        )
    )

# ================= OPTION 1 =================
def system_info():
    clear()
    info = f"""
[cyan]OS:[/cyan] {platform.system()}
[cyan]OS Version:[/cyan] {platform.release()}
[cyan]Machine:[/cyan] {platform.machine()}
[cyan]Python Version:[/cyan] {platform.python_version()}
[cyan]Hostname:[/cyan] {socket.gethostname()}
"""
    console.print(Panel(info, title="[bold green]SYSTEM INFO[/bold green]"))
    pause()

# ================= OPTION 2 =================
def internet_check():
    clear()
    console.print(Panel("[cyan]Checking Internet Connection...[/cyan]"))
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        console.print(Panel("[green]✅ Internet Connected[/green]", title="RESULT"))
    except OSError:
        console.print(Panel("[red]❌ No Internet Connection[/red]", title="RESULT"))
    pause()

# ================= OPTION 3 =================
def ip_information():
    clear()
    ip = input("Target IP (খালি রাখলে নিজের IP): ").strip()
    url = f"http://ip-api.com/json/{ip}" if ip else "http://ip-api.com/json/"

    try:
        r = requests.get(url, timeout=10).json()
        if r["status"] != "success":
            console.print(Panel("[red]Invalid IP or API error[/red]"))
        else:
            info = f"""
[cyan]IP:[/cyan] {r.get('query')}
[cyan]Country:[/cyan] {r.get('country')}
[cyan]Region:[/cyan] {r.get('regionName')}
[cyan]City:[/cyan] {r.get('city')}
[cyan]ISP:[/cyan] {r.get('isp')}
[cyan]Timezone:[/cyan] {r.get('timezone')}
"""
            console.print(Panel(info, title="[bold green]IP INFORMATION[/bold green]"))
    except Exception as e:
        console.print(Panel(f"[red]Error:[/red] {e}"))

    pause()

# ================= OPTION 4 =================
def about_tool():
    clear()
    console.print(
        Panel(
            f"""
[bold cyan]UTILITY TOOL[/bold cyan]

Version : {VERSION}
Author  : {AUTHOR}
Purpose : {PURPOSE}

[yellow]This tool is for learning Python,
API usage, menu systems and terminal UI.[/yellow]
            """,
            title="[bold magenta]ABOUT[/bold magenta]"
        )
    )
    pause()

# ================= EXIT =================
def exit_tool():
    clear()
    console.print("[red]Tool বন্ধ হচ্ছে...[/red]")
    time.sleep(1)
    exit()

# ================= MENU =================
def main_menu():
    while True:
        clear()
        banner()
        print("""
[bold cyan]1[/bold cyan] ➤ System Information
[bold cyan]2[/bold cyan] ➤ Internet Check
[bold cyan]3[/bold cyan] ➤ IP Information (API)
[bold cyan]4[/bold cyan] ➤ About Tool
[bold cyan]5[/bold cyan] ➤ Exit
        """)

        choice = IntPrompt.ask("[green]একটা অপশন বেছে নাও[/green]")

        if choice == 1:
            system_info()
        elif choice == 2:
            internet_check()
        elif choice == 3:
            ip_information()
        elif choice == 4:
            about_tool()
        elif choice == 5:
            exit_tool()
        else:
            print("[red]❌ ভুল অপশন[/red]")
            time.sleep(1)

# ================= START =================
if __name__ == "__main__":
    animated_banner()
    main_menu()
