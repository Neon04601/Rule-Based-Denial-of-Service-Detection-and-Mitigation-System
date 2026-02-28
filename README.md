RULE-BASED DENIAL OF SERVICE DETECTION AND MITIGATION SYSTEM

The system is designed to detect potential DoS attacks in real-time using predefined rules by analyzing packet data and applying mitigation strategies such as blocking the source IP addresses through firewall rules. 

TOOLS AND TECHNOLOGIES USED

• Python – this is the programming language

• Flask – It provides a web interface for the admin dashboards 

• Scapy – Used for sniffing packets 

• Socket – Used for network communication 

• Windows Netsh – Used for the firewall rules. 

• CMD – Used to run Python scripts 

• HTML/CSS - Used to design the user interface


SYSTEM COMPONENTS 

• Mitigation.py 
Functionality: Sniffs packets using Scapy and detects patterns of abnormal 
traffic (UDP floods). 
Mitigation: When a DoS pattern is detected, the script triggers a Netsh 
command to block the offending IP address. 

• flood_test.py 
Purpose: Simulates a DoS attack by sending a flood of packets from one IP. 
Used for: Testing the detection and response of mitigation.py 

• Routes.py 
Purpose: Hosts the Flask web application. 
Features: 
• Displays real-time logs of detected attacks. 
• Has buttons for starting/stopping monitoring. 
• Allows log clearing. 
• Restricts access to authorized users only.

• Detection.py 
Purpose: Supports routes.py with backend functions such as packet 
processing and log management. 

HOW THE COMPONENTS FUNCTION

The system consists of four main components. They include: 

I. Detection (Detection.py file) 
This part of the system monitors network traffic using packet-sniffing techniques and identifies patterns indicative of a DoS attack. It uses the scapy and socket Python libraries on Python to capture incoming packets. It 
triggers alerts or mitigation responses when suspicious behavior is detected 

II. Mitigation (Mitigation.py file) 
This script is responsible for the automatic response once an attack is detected. It receives information from the detection component. If the packet traffic from an IP exceeds a certain threshold, the IP is flagged as suspicious. 
The system then uses Windows Netsh commands to block that IP address. The system avoids static blocking because of Ip spoofing. This is when an attacker disguises their Ip address and therefore gains access to a system 
despite being blocked. It includes a blocking method that continuously checks and blocks recurring offenders, enhancing the adaptability of the system. 

III. Attack Simulation (flood_test.py file) 
This file simulates a UDP flood attack to test how the DoS system would respond in a real-world scenario. It creates a flood of packets targeting a specific IP and port using Scapy and Python's socket library.
Python’s socket library. 

IV. Flask Dashboard/Admin Dashboard (routes.py file) 
This is the user interface of my system. It is a web-based dashboard built using Flask. Administrators can view system logs, monitor traffic activity, and control the detection process (start/stop monitoring, clear logs). 
Other parts are  Firewall rules creation (Netsh)

Testing
1.  Run mitigation.py file using administrative privileges
Steps: 
Open cmd as an administrator 
Run mitigation.py file using  
Result Expected 
The system listens to the ports for incoming traffic

2.  Simulate a DoS attack 
Steps: 
Open cmd using normal privileges 
Run flood_test.py file 
Result expected 
Packet sent! Message

3. Flask Dashboard Monitoring 
This ensures that the admin dashboard logs the attacks correctly. 
Steps: 
Run routes.py file 
Click on the link created/ paste the Ip address generated in a browser. 
Click on start monitoring, stop monitoring, or clear logs

What I Learnt

I was able to understand DoS attack patterns, the logic of designing rule based detection and mitigation and the importance of threasholds and false positives. Hopefully in the future i can interngrate machine learning into
the systen for easier and faster real time detection. 
