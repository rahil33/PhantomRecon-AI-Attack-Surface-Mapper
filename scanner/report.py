from datetime import datetime


def generate_report(results):

    filename="reports/security_report.md"


    with open(filename,"w") as f:

        f.write("# PhantomRecon Security Report\n\n")

        f.write(
        "Generated: "
        +str(datetime.now())
        )

        f.write("\n\n")

        for item in results:
            f.write(str(item))
            f.write("\n")


    print("[+] Report Created")
