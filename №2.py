import re

log_data = """
2023-10-25 12:30:45 [INFO] User ADMIN connected from 192.168.1.1
2023-10-25 12:31:02 [ERROR] Invalid input from 10.0.0.5, contact support@example.com
2023-10-25 12:32:15 [DEBUG] Packet sent to 255.255.255.0, response: FAILED
Server restarted by ADMIN, email: admin@server.com
"""

#Айпи
ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
ip4 = re.findall(ip_pattern, log_data)
print("IPv4 адреса:", ip4)

#Время
time_pattern = r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}'
time = re.findall(time_pattern, log_data)
print("Временные метки:", time)

#UPPERCASE
uppercase_pattern = r'\b[A-ZА-Я]{2,}\b'
uppercase_word = re.findall(uppercase_pattern, log_data)
print("UPPERCASE слова:", uppercase_word)

#email
email_pattern = r'\b[\w.-]+@[\w.-]+\.\w+\b'
prot_log = re.sub(email_pattern, '[EMAIL PROTECTED]', log_data)
print(f'\nЛог с защищенными email:\n {prot_log}')