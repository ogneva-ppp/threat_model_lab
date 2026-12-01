# Практическая работа №5

## Моделирование угроз интернет-магазина

**Выполнили:** Огнева Полина, Фоменко Эльвира

**Группа:** Б1123-38.03.05 ба(2)

## Название модели

Online shop: order and payment

## Описание модели

Threat model of the checkout process

## Диаграмма потоков данных

![DFD](dfd_reference.png)

## Выявленные угрозы

| ID | Компонент | Описание угрозы | Уровень опасности |
|---|---|---|---|
| 1 | Frontend | Server Side Include (SSI) Injection | High |
| 2 | Frontend | Command Line Execution through SQL Injection | Very High |
| 3 | Frontend | Authentication Abuse/ByPass | Medium |
| 4 | Frontend | Excavation | Medium |
| 5 | Frontend | Double Encoding | Medium |
| 6 | Frontend | Privilege Abuse | Medium |
| 7 | Frontend | Flooding | Medium |
| 8 | Frontend | Path Traversal | Very High |
| 9 | Frontend | Excessive Allocation | Medium |
| 10 | Frontend | Format String Injection | High |
| 11 | Frontend | LDAP Injection | High |
| 12 | Frontend | Parameter Injection | Medium |
| 13 | Frontend | Relative Path Traversal | High |
| 14 | Frontend | Input Data Manipulation | Medium |
| 15 | Frontend | Dictionary-based Password Attack | High |
| 16 | Frontend | Footprinting | Very Low |
| 17 | Frontend | Using Malicious Files | Very High |
| 18 | Frontend | Web Application Fingerprinting | Low |
| 19 | Frontend | XSS Targeting Non-Script Elements | Very High |
| 20 | Frontend | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 21 | Frontend | Embedding Scripts within Scripts | High |
| 22 | Frontend | PHP Remote File Inclusion | High |
| 23 | Frontend | Principal Spoof | Medium |
| 24 | Frontend | XSS Targeting Error Pages | Medium |
| 25 | Frontend | XSS Using Alternate Syntax | High |
| 26 | Frontend | Encryption Brute Forcing | Low |
| 27 | Frontend | Manipulate Registry Information | Medium |
| 28 | Frontend | Removing Important Client Functionality | High |
| 29 | Frontend | XSS Using MIME Type Mismatch | Medium |
| 30 | Frontend | Exploitation of Trusted Credentials | High |
| 31 | Frontend | Functionality Misuse | Medium |
| 32 | Frontend | Fuzzing and observing application log data/errors for application mapping | Low |
| 33 | Frontend | Exploiting Trust in Client | High |
| 34 | Frontend | XML External Entities Blowup | Medium |
| 35 | Frontend | Session Credential Falsification through Manipulation | Medium |
| 36 | Frontend | DTD Injection | Medium |
| 37 | Frontend | XML Attribute Blowup | High |
| 38 | Frontend | XSS Targeting URI Placeholders | High |
| 39 | Frontend | XSS Using Doubled Characters | Medium |
| 40 | Frontend | SOAP Array Overflow | High |
| 41 | Frontend | HTTP Response Smuggling | Medium |
| 42 | Frontend | HTTP Request Smuggling | High |
| 43 | Frontend | Session Credential Falsification through Prediction | High |
| 44 | Frontend | Session Hijacking - ServerSide | Very High |
| 45 | API gateway | Server Side Include (SSI) Injection | High |
| 46 | API gateway | Command Line Execution through SQL Injection | Very High |
| 47 | API gateway | Authentication Abuse/ByPass | Medium |
| 48 | API gateway | Excavation | Medium |
| 49 | API gateway | Double Encoding | Medium |
| 50 | API gateway | Privilege Abuse | Medium |
| 51 | API gateway | Flooding | Medium |
| 52 | API gateway | Path Traversal | Very High |
| 53 | API gateway | Excessive Allocation | Medium |
| 54 | API gateway | Format String Injection | High |
| 55 | API gateway | LDAP Injection | High |
| 56 | API gateway | Parameter Injection | Medium |
| 57 | API gateway | Relative Path Traversal | High |
| 58 | API gateway | Input Data Manipulation | Medium |
| 59 | API gateway | Dictionary-based Password Attack | High |
| 60 | API gateway | Footprinting | Very Low |
| 61 | API gateway | Using Malicious Files | Very High |
| 62 | API gateway | Web Application Fingerprinting | Low |
| 63 | API gateway | XSS Targeting Non-Script Elements | Very High |
| 64 | API gateway | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 65 | API gateway | Embedding Scripts within Scripts | High |
| 66 | API gateway | PHP Remote File Inclusion | High |
| 67 | API gateway | Principal Spoof | Medium |
| 68 | API gateway | XSS Targeting Error Pages | Medium |
| 69 | API gateway | XSS Using Alternate Syntax | High |
| 70 | API gateway | Encryption Brute Forcing | Low |
| 71 | API gateway | Manipulate Registry Information | Medium |
| 72 | API gateway | Removing Important Client Functionality | High |
| 73 | API gateway | XSS Using MIME Type Mismatch | Medium |
| 74 | API gateway | Exploitation of Trusted Credentials | High |
| 75 | API gateway | Functionality Misuse | Medium |
| 76 | API gateway | Fuzzing and observing application log data/errors for application mapping | Low |
| 77 | API gateway | Exploiting Trust in Client | High |
| 78 | API gateway | XML External Entities Blowup | Medium |
| 79 | API gateway | Session Credential Falsification through Manipulation | Medium |
| 80 | API gateway | DTD Injection | Medium |
| 81 | API gateway | XML Attribute Blowup | High |
| 82 | API gateway | XSS Targeting URI Placeholders | High |
| 83 | API gateway | XSS Using Doubled Characters | Medium |
| 84 | API gateway | SOAP Array Overflow | High |
| 85 | API gateway | HTTP Response Smuggling | Medium |
| 86 | API gateway | HTTP Request Smuggling | High |
| 87 | API gateway | Session Credential Falsification through Prediction | High |
| 88 | API gateway | Session Hijacking - ServerSide | Very High |
| 89 | Order service | Server Side Include (SSI) Injection | High |
| 90 | Order service | Command Line Execution through SQL Injection | Very High |
| 91 | Order service | Authentication Abuse/ByPass | Medium |
| 92 | Order service | Excavation | Medium |
| 93 | Order service | Double Encoding | Medium |
| 94 | Order service | Privilege Abuse | Medium |
| 95 | Order service | Flooding | Medium |
| 96 | Order service | Path Traversal | Very High |
| 97 | Order service | Excessive Allocation | Medium |
| 98 | Order service | Format String Injection | High |
| 99 | Order service | LDAP Injection | High |
| 100 | Order service | Parameter Injection | Medium |
| 101 | Order service | Relative Path Traversal | High |
| 102 | Order service | Input Data Manipulation | Medium |
| 103 | Order service | Dictionary-based Password Attack | High |
| 104 | Order service | Footprinting | Very Low |
| 105 | Order service | Using Malicious Files | Very High |
| 106 | Order service | Web Application Fingerprinting | Low |
| 107 | Order service | XSS Targeting Non-Script Elements | Very High |
| 108 | Order service | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 109 | Order service | Embedding Scripts within Scripts | High |
| 110 | Order service | PHP Remote File Inclusion | High |
| 111 | Order service | Principal Spoof | Medium |
| 112 | Order service | XSS Targeting Error Pages | Medium |
| 113 | Order service | XSS Using Alternate Syntax | High |
| 114 | Order service | Encryption Brute Forcing | Low |
| 115 | Order service | Manipulate Registry Information | Medium |
| 116 | Order service | Removing Important Client Functionality | High |
| 117 | Order service | XSS Using MIME Type Mismatch | Medium |
| 118 | Order service | Exploitation of Trusted Credentials | High |
| 119 | Order service | Functionality Misuse | Medium |
| 120 | Order service | Fuzzing and observing application log data/errors for application mapping | Low |
| 121 | Order service | Exploiting Trust in Client | High |
| 122 | Order service | XML External Entities Blowup | Medium |
| 123 | Order service | Session Credential Falsification through Manipulation | Medium |
| 124 | Order service | DTD Injection | Medium |
| 125 | Order service | XML Attribute Blowup | High |
| 126 | Order service | XSS Targeting URI Placeholders | High |
| 127 | Order service | XSS Using Doubled Characters | Medium |
| 128 | Order service | SOAP Array Overflow | High |
| 129 | Order service | HTTP Response Smuggling | Medium |
| 130 | Order service | HTTP Request Smuggling | High |
| 131 | Order service | Session Credential Falsification through Prediction | High |
| 132 | Order service | Session Hijacking - ServerSide | Very High |
| 133 | Payment gateway | Server Side Include (SSI) Injection | High |
| 134 | Payment gateway | Command Line Execution through SQL Injection | Very High |
| 135 | Payment gateway | Authentication Abuse/ByPass | Medium |
| 136 | Payment gateway | Excavation | Medium |
| 137 | Payment gateway | Double Encoding | Medium |
| 138 | Payment gateway | Privilege Abuse | Medium |
| 139 | Payment gateway | Flooding | Medium |
| 140 | Payment gateway | Path Traversal | Very High |
| 141 | Payment gateway | Excessive Allocation | Medium |
| 142 | Payment gateway | Format String Injection | High |
| 143 | Payment gateway | LDAP Injection | High |
| 144 | Payment gateway | Parameter Injection | Medium |
| 145 | Payment gateway | Relative Path Traversal | High |
| 146 | Payment gateway | Input Data Manipulation | Medium |
| 147 | Payment gateway | Dictionary-based Password Attack | High |
| 148 | Payment gateway | Footprinting | Very Low |
| 149 | Payment gateway | Using Malicious Files | Very High |
| 150 | Payment gateway | Web Application Fingerprinting | Low |
| 151 | Payment gateway | XSS Targeting Non-Script Elements | Very High |
| 152 | Payment gateway | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 153 | Payment gateway | Embedding Scripts within Scripts | High |
| 154 | Payment gateway | PHP Remote File Inclusion | High |
| 155 | Payment gateway | Principal Spoof | Medium |
| 156 | Payment gateway | XSS Targeting Error Pages | Medium |
| 157 | Payment gateway | XSS Using Alternate Syntax | High |
| 158 | Payment gateway | Encryption Brute Forcing | Low |
| 159 | Payment gateway | Manipulate Registry Information | Medium |
| 160 | Payment gateway | Removing Important Client Functionality | High |
| 161 | Payment gateway | XSS Using MIME Type Mismatch | Medium |
| 162 | Payment gateway | Exploitation of Trusted Credentials | High |
| 163 | Payment gateway | Functionality Misuse | Medium |
| 164 | Payment gateway | Fuzzing and observing application log data/errors for application mapping | Low |
| 165 | Payment gateway | Exploiting Trust in Client | High |
| 166 | Payment gateway | XML External Entities Blowup | Medium |
| 167 | Payment gateway | Session Credential Falsification through Manipulation | Medium |
| 168 | Payment gateway | DTD Injection | Medium |
| 169 | Payment gateway | XML Attribute Blowup | High |
| 170 | Payment gateway | XSS Targeting URI Placeholders | High |
| 171 | Payment gateway | XSS Using Doubled Characters | Medium |
| 172 | Payment gateway | SOAP Array Overflow | High |
| 173 | Payment gateway | HTTP Response Smuggling | Medium |
| 174 | Payment gateway | HTTP Request Smuggling | High |
| 175 | Payment gateway | Session Credential Falsification through Prediction | High |
| 176 | Payment gateway | Session Hijacking - ServerSide | Very High |
| 177 | Order database | Privilege Abuse | Medium |
| 178 | Order database | Excessive Allocation | Medium |
| 179 | Order database | Encryption Brute Forcing | Low |
| 180 | Order database | Audit Log Manipulation | High |
| 181 | Redis sessions | Privilege Abuse | Medium |
| 182 | Redis sessions | Excessive Allocation | Medium |
| 183 | Redis sessions | Encryption Brute Forcing | Low |
| 184 | Redis sessions | Audit Log Manipulation | High |
| 185 | Cart and checkout | Interception | Medium |
| 186 | Cart and checkout | Content Spoofing | Medium |
| 187 | Cart and checkout | Sniffing Attacks | Medium |
| 188 | Cart and checkout | Communication Channel Manipulation | High |
| 189 | Cart and checkout | Client-Server Protocol Manipulation | Medium |
| 190 | Business request | Interception | Medium |
| 191 | Business request | Content Spoofing | Medium |
| 192 | Business request | Sniffing Attacks | Medium |
| 193 | Business request | Communication Channel Manipulation | High |
| 194 | Business request | Client-Server Protocol Manipulation | Medium |
| 195 | Create order | Interception | Medium |
| 196 | Create order | Content Spoofing | Medium |
| 197 | Create order | Sniffing Attacks | Medium |
| 198 | Create order | Communication Channel Manipulation | High |
| 199 | Create order | Client-Server Protocol Manipulation | Medium |
| 200 | Read and write orders | Interception | Medium |
| 201 | Read and write orders | Content Spoofing | Medium |
| 202 | Read and write orders | Sniffing Attacks | Medium |
| 203 | Read and write orders | Communication Channel Manipulation | High |
| 204 | Read and write orders | Client-Server Protocol Manipulation | Medium |
| 205 | Initiate payment | Interception | Medium |
| 206 | Initiate payment | Content Spoofing | Medium |
| 207 | Initiate payment | Sniffing Attacks | Medium |
| 208 | Initiate payment | Communication Channel Manipulation | High |
| 209 | Initiate payment | Client-Server Protocol Manipulation | Medium |
| 210 | Check session | Interception | Medium |
| 211 | Check session | Content Spoofing | Medium |
| 212 | Check session | Sniffing Attacks | Medium |
| 213 | Check session | Communication Channel Manipulation | High |
| 214 | Check session | Client-Server Protocol Manipulation | Medium |
| 215 | Payment status | Interception | Medium |
| 216 | Payment status | Content Spoofing | Medium |
| 217 | Payment status | Sniffing Attacks | Medium |
| 218 | Payment status | Communication Channel Manipulation | High |
| 219 | Payment status | Client-Server Protocol Manipulation | Medium |

