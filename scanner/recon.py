import nmap
from rich.console import Console
from datetime import datetime


console = Console()

scanner = nmap.PortScanner()

target = input("Enter Target IP: ")

console.print("[+] PhantomRecon Started", style="green")

scanner.scan(
    target,
    arguments="-sV"
)


results=[]


for host in scanner.all_hosts():

    results.append(f"Target: {host}")

    for proto in scanner[host].all_protocols():

        ports=scanner[host][proto].keys()

        for port in ports:

            service=scanner[host][proto][port]

            finding=f"""
Port: {port}
State: {service['state']}
Service: {service['name']}
Version: {service['version']}
"""

            print(finding)

            results.append(finding)



with open("reports/security_report.md","w") as file:

    file.write("# PhantomRecon Security Report\n\n")

    file.write(
        "Generated: "
        +str(datetime.now())
        +"\n\n"
    )

    for item in results:
        file.write(item)
        file.write("\n")


console.print(
"[+] Report Generated Successfully",
style="blue"
)
