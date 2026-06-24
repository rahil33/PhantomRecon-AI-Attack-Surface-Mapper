# PhantomRecon AI Attack Surface Mapper 🛡️

## Overview

PhantomRecon is a Python-based reconnaissance and attack surface analysis framework designed to automate the initial stages of security assessment.

The project combines network reconnaissance, service enumeration, vulnerability discovery concepts, automated reporting, and AI-assisted security analysis to support penetration testing workflows.

The main goal of this project is to understand how security professionals collect information, analyze exposed services, and convert technical findings into actionable security reports.

---

## Why I Built This

During penetration testing, reconnaissance is one of the most important phases before vulnerability analysis.

Instead of only using existing security tools, I wanted to understand how reconnaissance engines work internally by building my own automation framework.

This project helped me understand:

- Network scanning logic
- Service enumeration
- Vulnerability discovery workflow
- Security automation
- Technical report generation

---

## Features

Current Features:

✔ Target host scanning  
✔ TCP port discovery  
✔ Service identification  
✔ Version detection  
✔ Automated Markdown security reports  
✔ Organized evidence collection workflow  


Planned Advanced Features:

- CVE intelligence mapping
- AI-powered vulnerability explanation
- Risk scoring system
- MITRE ATT&CK mapping
- Web dashboard

---

## Project Architecture


Target System

↓

PhantomRecon Scanner

↓

Nmap Service Enumeration

↓

Result Processing Engine

↓

Report Generator

↓

Security Assessment Report


---

## Tools & Technologies

### Programming

- Python


### Security Tools

- Nmap
- Kali Linux


### Python Libraries

- python-nmap
- Rich
- Requests


### Future AI Integration

- Ollama
- Local LLM Models
- LangChain


---

## Installation

Clone repository:

```bash
git clone https://github.com/rahil33/PhantomRecon-AI-Attack-Surface-Mapper.git

#Create virtual environment:

python3 -m venv venv

#Activate:

source venv/bin/activate

#Install dependencies:

pip install -r requirements.txt

#Usage

#Run:

python scanner/recon.py

Enter target:

#Example:

192.168.56.101

#Output:

Port: 445

State:
Open

Service:
Microsoft-DS

#A report is automatically generated:

reports/security_report.md

#Screenshots

Project Structure

Scan Execution

Automated Report Generation

Security Testing Environment

#Testing performed using:

Kali Linux attacker machine
Windows virtual machine target
Local authorized lab network

#Skills Demonstrated

Reconnaissance Automation
Network Security
Python Security Tool Development
Vulnerability Assessment Concepts
Report Automation
Offensive Security Methodology

#Disclaimer

This project was created strictly for cybersecurity education and authorized security testing environments.

Do not scan systems without permission
